"""Aggregate the recorded R2 documentary judgments; do not verify source truth.

Inputs in models/: r2_reference_assessment.json and r2_refined_variations.json.
Default outputs: results/r2/ beside this script. Uses only the Python standard
library. This is Part 1 documentary assessment, not a Part 2 simulation.
"""

import argparse
import csv
import json
import math
import sys
from pathlib import Path


VERDICTS = {'supported', 'unsupported', 'undetermined', 'not_applicable'}
EVIDENCE_TYPES = {'documented_baseline_design', 'atam_derived_refinement', 'documented_reference_design'}


def read_json(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f'{path.name}: duplicate JSON key {key}')
            result[key] = value
        return result
    return json.loads(path.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)


def strings(value, label, required=False):
    if not isinstance(value, list) or any(not isinstance(v, str) or not v.strip() for v in value):
        raise ValueError(f'{label} must be a list of nonempty strings.')
    if len(value) != len(set(value)) or (required and not value):
        raise ValueError(f'{label} contains duplicates or is empty when required.')
    return value


def indexed(items, label):
    if not isinstance(items, list):
        raise ValueError(f'{label} must be a list.')
    result = {}
    for item in items:
        if not isinstance(item, dict):
            raise ValueError(f'Each {label} entry must be an object.')
        key = item.get('id')
        if not isinstance(key, str) or not key.strip() or key in result:
            raise ValueError(f'Invalid or duplicate {label} ID: {key}')
        result[key] = item
    return result


def classification(verdicts):
    """Unresolved judgments prevent full coverage; inapplicable checks add no support."""
    applicable = [value for value in verdicts if value != 'not_applicable']
    if not applicable:
        return 'not_applicable'
    if 'undetermined' in applicable:
        return 'undetermined'
    if all(value == 'supported' for value in applicable):
        return 'full'
    if all(value == 'unsupported' for value in applicable):
        return 'none'
    return 'partial'


def review(check, configuration):
    """Select a whole configuration override, otherwise the shared assessment."""
    assessment = check.get('configuration_overrides', {}).get(configuration, check.get('assessment'))
    if not isinstance(assessment, dict):
        raise ValueError(f"Assessment must be an object: {check['id']}")
    verdict = assessment.get('verdict')
    if verdict not in VERDICTS:
        raise ValueError(f"Invalid verdict for {check['id']}: {verdict}")
    refs = strings(assessment.get('supporting_evidence_refs', []), f"Review evidence for {check['id']}")
    strings(assessment.get('open_questions', []), f"Review questions for {check['id']}")
    for field in ('assessed_by', 'rationale'):
        if not isinstance(assessment.get(field, ''), str):
            raise ValueError(f"{field} must be text: {check['id']}")
    if verdict != 'undetermined' and (
        not assessment.get('assessed_by', '').strip()
        or not assessment.get('rationale', '').strip()
        or not refs
    ):
        raise ValueError(f"A determined verdict requires assessor, rationale and evidence: {check['id']}")
    return assessment


def contributors(check, configuration):
    """C27 contributes only in configurations whose ownership override adds it."""
    return check.get('configuration_component_overrides', {}).get(configuration, check['components'])


def validate_models(model, variations):
    if not isinstance(model, dict) or not isinstance(variations, dict):
        raise ValueError('Both R2 model files must contain JSON objects.')
    if model.get('schema_version') not in {'1.0', '1.1'} or model.get('requirement_id') != 'R2':
        raise ValueError('Expected R2 assessment schema 1.0 or 1.1.')
    if variations.get('schema_version') != '1.0' or variations.get('scope') != 'R2':
        raise ValueError('Expected R2 variation schema 1.0.')
    if model.get('assessment_target') != 'conceptual_reference_architecture':
        raise ValueError('Expected a conceptual reference architecture assessment.')
    if model.get('flow_id') != variations.get('flow_id') or not model.get('flow_id'):
        raise ValueError('The R2 files must identify the same flow.')
    checks = indexed(model.get('checks'), 'check')
    capabilities = indexed(model.get('capabilities'), 'capability')
    configurations = indexed(variations.get('configurations'), 'configuration')
    variants = indexed(variations.get('variations'), 'variation')
    if not checks or not capabilities or not configurations:
        raise ValueError('Checks, capabilities and configurations are required.')

    # The prepared R2 comparison adds a component; it is not a C6 replacement.
    additions = {}
    for key, variant in variants.items():
        change = variant.get('change', {})
        if change.get('type') != 'add_component':
            raise ValueError(f'Unsupported R2 variation type: {key}')
        cid = change.get('component_id')
        if not isinstance(cid, str) or not cid.strip():
            raise ValueError(f'Added component ID missing: {key}')
        additions[key] = cid
    for key, configuration in configurations.items():
        if configuration.get('evidence_type') not in EVIDENCE_TYPES:
            raise ValueError(f'Invalid configuration evidence type: {key}')
        inventory = set(strings(configuration.get('component_ids'), f'Components for {key}', required=True))
        selected = strings(configuration.get('variation_ids'), f'Variations for {key}')
        if set(selected) - set(variants):
            raise ValueError(f'Unknown selected variation: {key}')
        selected_additions = [additions[item] for item in selected]
        if len(selected_additions) != len(set(selected_additions)):
            raise ValueError(f'A component is added twice: {key}')
        if not set(selected_additions) <= inventory:
            raise ValueError(f'A selected added component is absent from {key}')
        if any(cid in inventory and variant not in selected for variant, cid in additions.items()):
            raise ValueError(f'An added component appears without its variation: {key}')

    if strings(model.get('supporting_flow_checks', []), 'Supporting-flow checks'):
        raise ValueError('Use supplementary_flow_checks for separate audit observations.')
    supplementary = strings(model.get('supplementary_flow_checks', []), 'Supplementary checks')
    diagnostic = strings(model.get('diagnostic_checks', []), 'Diagnostic checks')
    connections = strings(model.get('structural_connection_checks', []), 'Structural connection checks')
    required = set()
    for capability in capabilities.values():
        required.update(strings(capability.get('mandatory_checks'), f"Checks for {capability['id']}", required=True))
    groups = [required, set(supplementary), set(diagnostic), set(connections)]
    if any(groups[i] & groups[j] for i in range(len(groups)) for j in range(i + 1, len(groups))):
        raise ValueError('Direct, supplementary, diagnostic and structural check sets must be disjoint.')
    if set.union(*groups) != set(checks):
        raise ValueError('Every check must belong to exactly one coverage scope; check IDs must exist.')
    all_components = {cid for config in configurations.values() for cid in config['component_ids']}
    for key, check in checks.items():
        if check.get('kind') not in {'behaviour', 'interface', 'state'}:
            raise ValueError(f'Invalid check kind: {key}')
        for field in ('criterion', 'minimum_architectural_evidence'):
            if not isinstance(check.get(field), str) or not check[field].strip():
                raise ValueError(f'{field} must be nonempty text: {key}')
        strings(check.get('components'), f'Components for {key}', required=True)
        strings(check.get('evidence_refs'), f'Source references for {key}')
        strings(check.get('open_questions', []), f'Questions for {key}')
        expected_scope = ('direct' if key in required else 'supplementary' if key in supplementary
                          else 'structural' if key in connections else 'diagnostic')
        if check.get('assessment_scope') != expected_scope:
            raise ValueError(f'Check scope differs from its coverage group: {key}')
        for field in ('configuration_overrides', 'configuration_component_overrides'):
            overrides = check.get(field, {})
            if not isinstance(overrides, dict) or set(overrides) - set(configurations):
                raise ValueError(f'Invalid or unknown configuration in {field}: {key}')
        # Validate the shared judgment even if every current configuration overrides it.
        review({**check, 'configuration_overrides': {}}, '__shared__')
        for configuration, config in configurations.items():
            review(check, configuration)
            owners = strings(contributors(check, configuration), f'Contributors for {key}/{configuration}', required=True)
            allowed = all_components if key in diagnostic else set(config['component_ids'])
            if not set(owners) <= allowed:
                raise ValueError(f'Unknown or absent component in {key}/{configuration}')
    if model.get('schema_version') == '1.1':
        pairs = indexed([
            dict(entry, id=entry.get('interaction_id'))
            for entry in model.get('interface_reviews', [])
        ], 'interface review')
        if not pairs:
            raise ValueError('Schema 1.1 requires paired interface reviews.')
        paired = set()
        for interaction_id, pair in pairs.items():
            for dimension in ('connection', 'contract'):
                key = pair.get(f'{dimension}_check_id')
                if key not in checks or key in paired:
                    raise ValueError(f'Missing or reused interface check: {interaction_id}/{dimension}')
                check = checks[key]
                if (key != f'{interaction_id}-{dimension.upper()}'
                        or check.get('kind') != 'interface'
                        or check.get('interface_dimension') != dimension
                        or check.get('flow_interaction_ids') != [interaction_id]):
                    raise ValueError(f'Invalid interface dimension or interaction: {key}')
                if (dimension == 'connection') != (key in connections):
                    raise ValueError(f'Connection check must use structural scope: {key}')
                if dimension == 'contract' and key not in required | set(supplementary):
                    raise ValueError(f'Contract must use direct or supplementary functional scope: {key}')
                paired.add(key)
        if paired != {key for key, check in checks.items() if check['kind'] == 'interface'}:
            raise ValueError('Every individual interface check must have exactly one pair.')
    for collection in ('responsibility_checks', 'state_checks'):
        for item in indexed(variations.get(collection, []), collection).values():
            refs = strings(item.get('assessment_check_ids', []), f"Assessment links for {item['id']}")
            if set(refs) - set(checks):
                raise ValueError(f"Unknown assessment link: {item['id']}")
    for target in indexed(model.get('scenario_performance_targets', []), 'performance target').values():
        maximum = target.get('maximum_seconds')
        if isinstance(maximum, bool) or not isinstance(maximum, (int, float)) or not math.isfinite(maximum) or maximum <= 0:
            raise ValueError(f"Invalid performance target: {target['id']}")
        status = target.get('measurement_status')
        if not isinstance(status, dict) or set(status) != set(configurations):
            raise ValueError(f"Target measurement status must cover every configuration: {target['id']}")
        if any(not isinstance(value, str) or not value.strip() for value in status.values()):
            raise ValueError(f"Invalid measurement status: {target['id']}")
        strings(target.get('source_refs', []), f"Target sources for {target['id']}")
    return checks, capabilities, configurations, required, supplementary, diagnostic, connections


def counts(verdicts):
    return {
        'supported_checks': verdicts.count('supported'),
        'unsupported_checks': verdicts.count('unsupported'),
        'unresolved_checks': verdicts.count('undetermined'),
        'not_applicable_checks': verdicts.count('not_applicable'),
    }


def aggregate(model, variations):
    checks, capabilities, configurations, required, supplementary, diagnostic, connections = validate_models(model, variations)
    tables = {key: [] for key in ('criteria', 'components', 'capabilities', 'requirements', 'audit', 'diagnostics', 'atam', 'targets', 'interfaces')}
    for configuration, config in configurations.items():
        reviews = {key: review(check, configuration) for key, check in checks.items()}
        shared = {'configuration': configuration, 'configuration_evidence_type': config['evidence_type'], 'requirement': 'R2'}
        for key, check in checks.items():
            assessed = reviews[key]
            tables['criteria'].append({
                **shared, 'check': key, 'kind': check['kind'], 'scope': check['assessment_scope'],
                'assessment_dimension': check.get('interface_dimension', check.get('assessment_dimension', '')),
                'applicability': check.get('applicability', ''),
                'components': '|'.join(contributors(check, configuration)), 'criterion': check['criterion'],
                'minimum_architectural_evidence': check['minimum_architectural_evidence'],
                'verdict': assessed['verdict'], 'assessed_by': assessed.get('assessed_by', ''),
                'assessment_origin': 'configuration_override' if configuration in check.get('configuration_overrides', {}) else 'shared_assessment',
                'rationale': assessed.get('rationale', ''),
                'interpretation_type': assessed.get('interpretation_type', ''),
                'source_refs': ' | '.join(check['evidence_refs']),
                'review_evidence_refs': ' | '.join(assessed.get('supporting_evidence_refs', [])),
                'open_questions': ' | '.join(assessed.get('open_questions', check.get('open_questions', []))),
                'flow_step_ids': '|'.join(check.get('flow_step_ids', [])),
                'flow_interaction_ids': '|'.join(check.get('flow_interaction_ids', [])),
                'supporting_flow_interaction_ids': '|'.join(check.get('supporting_flow_interaction_ids', [])),
            })
        for pair in model.get('interface_reviews', []):
            connection_id = pair['connection_check_id']
            contract_id = pair['contract_check_id']
            row = {**shared, 'interaction': pair['interaction_id']}
            for dimension, key in [('connection', connection_id), ('contract', contract_id)]:
                assessed = reviews[key]
                row.update({
                    f'{dimension}_check': key, f'{dimension}_verdict': assessed['verdict'],
                    f'{dimension}_scope': checks[key]['assessment_scope'],
                    f'{dimension}_rationale': assessed.get('rationale', ''),
                    f'{dimension}_evidence': ' | '.join(assessed.get('supporting_evidence_refs', [])),
                })
            row['claim_boundary'] = 'Recorded documentary judgments; no implementation or source-truth verification.'
            tables['interfaces'].append(row)
        owners = {cid for key in required for cid in contributors(checks[key], configuration)}
        for component in sorted(owners):
            ids = [key for key in sorted(required) if component in contributors(checks[key], configuration)]
            values = [reviews[key]['verdict'] for key in ids]
            tables['components'].append({
                **shared, 'component': component, 'contribution_coverage': classification(values),
                'criterion_ids': '|'.join(ids), **counts(values),
                'scope': 'assigned contribution within selected R2/S12 scope; not whole R2 satisfaction',
            })
        for key, capability in capabilities.items():
            ids = capability['mandatory_checks']
            values = [reviews[item]['verdict'] for item in ids]
            tables['capabilities'].append({
                **shared, 'capability': key, 'coverage': classification(values),
                'criterion_ids': '|'.join(ids), 'supported_checks': values.count('supported'),
                'not_applicable_checks': values.count('not_applicable'),
                'unresolved_checks': '|'.join(item for item in ids if reviews[item]['verdict'] == 'undetermined'),
                'unsupported_checks': '|'.join(item for item in ids if reviews[item]['verdict'] == 'unsupported'),
                'scope': capability.get('scope_note', model['assessment_scope']['coverage_label']),
            })
        values = [reviews[key]['verdict'] for key in sorted(required)]
        tables['requirements'].append({
            **shared, 'assessment_target': model['assessment_target'], 'coverage': classification(values),
            **counts(values), 'assessment_status': model.get('assessment_status', ''),
            'scope': model['assessment_scope']['coverage_label'],
            'implementation_assurance': 'not_assessed', 'full_S12_conformance': 'not_established_by_this_script',
            'structural_connection_coverage': classification([reviews[key]['verdict'] for key in connections]),
            'unresolved_structural_connections': '|'.join(key for key in connections if reviews[key]['verdict'] == 'undetermined'),
        })
        if supplementary:
            values = [reviews[key]['verdict'] for key in supplementary]
            tables['audit'].append({
                **shared, 'scope': 'supporting audit; separate from direct R2 capability counts; required for complete S12 validation',
                'coverage': classification(values), 'criterion_ids': '|'.join(supplementary),
                'supported_checks': values.count('supported'), 'unsupported_checks': values.count('unsupported'),
                'not_applicable_checks': values.count('not_applicable'),
                'unresolved_checks': '|'.join(key for key in supplementary if reviews[key]['verdict'] == 'undetermined'),
            })
        for key in diagnostic:
            assessed = reviews[key]
            tables['diagnostics'].append({
                **shared, 'check': key, 'verdict': assessed['verdict'],
                'assessment_origin': 'configuration_override' if configuration in checks[key].get('configuration_overrides', {}) else 'shared_assessment',
                'rationale': assessed.get('rationale', ''),
                'review_evidence_refs': ' | '.join(assessed.get('supporting_evidence_refs', [])),
                'scope': 'diagnostic only; excluded from direct capability and component counts',
            })
        for target in model.get('scenario_performance_targets', []):
            tables['targets'].append({
                **shared, 'target': target['id'], 'scenario': target.get('scenario', ''),
                'measure': target['measure'], 'maximum_seconds': target['maximum_seconds'],
                'recorded_measurement_status': target['measurement_status'][configuration],
                'verification_status': 'not_verified_by_this_script',
                'clock_definition': target.get('clock_definition', ''),
                'scope': target.get('coverage_boundary', ''), 'source_refs': ' | '.join(target.get('source_refs', [])),
            })
    for entry in model.get('atam_comparison', []):
        tables['atam'].append({
            'gap': entry.get('gap', ''), 'original_claim': entry.get('original_claim', ''),
            'baseline_evidence': entry.get('baseline_evidence', ''),
            'refinement_mechanism': entry.get('refinement_mechanism', ''),
            'interpretation': entry['interpretation'],
            'assessment_scope': entry.get('assessment_scope', 'documentary_interpretation_not_independent_gap_reproduction'),
            'source_refs': ' | '.join(entry.get('source_refs', [])),
        })
    return tables


def write_csv(path, rows):
    if not rows:
        if path.exists():
            path.unlink()  # This named output must not preserve a stale optional result.
        return
    with path.open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def cell(value):
    return str(value).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('|', '\\|').replace('\n', ' ').replace('\r', ' ')


def markdown_table(columns, rows):
    lines = ['| ' + ' | '.join(label for label, _ in columns) + ' |', '| ' + ' | '.join('---' for _ in columns) + ' |']
    lines.extend('| ' + ' | '.join(cell(row.get(key, '')) for _, key in columns) + ' |' for row in rows)
    return '\n'.join(lines)


def write_report(path, model, variations, tables):
    lines = [
        '# R2 reference-architecture documentary assessment', '',
        f"Assessment status: {model.get('assessment_status', 'not specified')}", '',
        model['purpose'], '', model['assessment_scope']['coverage_label'], '',
        'This report aggregates recorded judgments. It does not inspect source documents, execute components, validate the component inventory, or perform performance measurements.', '',
        '## Configurations', '',
        markdown_table([('Configuration', 'id'), ('Evidence type', 'evidence_type'), ('Description', 'description')], variations['configurations']), '',
        'The C27-added configuration isolates G10. G2/C4.4 and the other ATAM additions are outside this variation comparison. The complete refined architecture is not evaluated here.', '',
        '## Direct functional coverage within the selected scope', '',
        markdown_table([('Configuration', 'configuration'), ('Coverage', 'coverage'), ('Supported', 'supported_checks'), ('Unsupported', 'unsupported_checks'), ('Unresolved', 'unresolved_checks'), ('Not applicable', 'not_applicable_checks')], tables['requirements']), '',
        'Counts use the unique union of mandatory capability checks. Shared checks are counted once at requirement level. Component counts overlap and must not be summed into the requirement total.', '',
        'Structural CONNECTION checks are excluded from functional counts. A full functional result would not establish complete architectural sufficiency while a required connection remains unresolved. Interface CONTRACT checks stay in their assigned direct or supplementary functional scope.', '',
        'The revised criterion set must not be compared numerically with an earlier set as if the architecture changed. Splitting review dimensions or adding previously unassessed interactions changes the counting basis.', '',
        'A full result would mean documentary functional support within the selected scope. It would not establish all R2 situations, implementation correctness, measured S12 conformance or the unique necessity of C27.', '',
        '## Capability coverage', '',
        markdown_table([('Configuration', 'configuration'), ('Capability', 'capability'), ('Coverage', 'coverage'), ('Unresolved checks', 'unresolved_checks'), ('Unsupported checks', 'unsupported_checks')], tables['capabilities']), '',
        '## Component contributions', '',
        markdown_table([('Configuration', 'configuration'), ('Component', 'component'), ('Contribution coverage', 'contribution_coverage'), ('Supported', 'supported_checks'), ('Unresolved', 'unresolved_checks'), ('Checks', 'criterion_ids')], tables['components']), '',
        'Only direct checks contribute here. C5 audit observations are reported separately. Configuration-specific contributor lists associate C27 only with the configuration that adds it.', '',
    ]
    if tables['interfaces']:
        lines.extend([
            '## Separate interface connection and contract judgments', '',
            'CONNECTION asks whether the logical information path is documented. CONTRACT asks whether its meaning, scope and applicable handling rules suffice for the selected behavior. A candidate flow arrow alone proves neither. The same threshold can produce different verdicts.', '',
            markdown_table([('Configuration', 'configuration'), ('Interaction', 'interaction'), ('Connection', 'connection_verdict'), ('Contract', 'contract_verdict'), ('Contract scope', 'contract_scope')], tables['interfaces']), '',
            'Release ordering across several interactions and cross-event audit linkage remain flow-level behavior checks, preserving their existing judgments. They are not extra individual interfaces.', '',
        ])
    for configuration in [entry['id'] for entry in variations['configurations']]:
        rows = [row for row in tables['criteria'] if row['configuration'] == configuration]
        lines.extend([
            f'## Criterion judgments: {configuration}', '',
            markdown_table([('Check', 'check'), ('Scope', 'scope'), ('Dimension', 'assessment_dimension'), ('Components', 'components'), ('Verdict', 'verdict'), ('Review origin', 'assessment_origin'), ('Architectural threshold', 'minimum_architectural_evidence'), ('Rationale', 'rationale'), ('Review evidence', 'review_evidence_refs'), ('Open questions', 'open_questions')], rows), '',
        ])
    for title, key, columns in [
        ('Supporting audit', 'audit', [('Configuration', 'configuration'), ('Coverage', 'coverage'), ('Unresolved checks', 'unresolved_checks')]),
        ('Named-component diagnostics', 'diagnostics', [('Configuration', 'configuration'), ('Check', 'check'), ('Verdict', 'verdict'), ('Rationale', 'rationale')]),
        ('Scenario timing targets; no performance measurements', 'targets', [('Configuration', 'configuration'), ('Target', 'target'), ('Maximum seconds', 'maximum_seconds'), ('Recorded status', 'recorded_measurement_status'), ('Clock boundary', 'clock_definition')]),
        ('Recorded interpretation against ATAM', 'atam', [('Gap', 'gap'), ('Original claim', 'original_claim'), ('Interpretation', 'interpretation'), ('Assessment scope', 'assessment_scope')]),
    ]:
        lines.extend([f'## {title}', '', markdown_table(columns, tables[key]) if tables[key] else 'No entries recorded.', ''])
    lines.extend(['Complete S12 conformance additionally requires its audit and timing conditions. The presence or absence of a named C27 alone is not a capability verdict.', '', '## Review priorities', ''])
    lines.extend('- ' + item for item in model.get('review_priorities', []))
    lines.extend(['', '## Evidence and scope boundaries', ''])
    lines.extend('- ' + item for item in variations.get('source_boundaries', []) + model.get('boundaries', []))
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')


def run(models, results, check_only=False):
    model = read_json(models / 'r2_reference_assessment.json')
    variations = read_json(models / 'r2_refined_variations.json')
    tables = aggregate(model, variations)
    if check_only:
        print('R2 model structure and configuration references passed. Documentary truth and component/flow declarations were not verified.')
        return tables
    results.mkdir(parents=True, exist_ok=True)
    for filename, key in [
        ('reference_criterion_assessment.csv', 'criteria'),
        ('reference_component_coverage.csv', 'components'),
        ('reference_capability_coverage.csv', 'capabilities'),
        ('reference_requirement_coverage.csv', 'requirements'),
        ('reference_supporting_flow_coverage.csv', 'audit'),
        ('reference_diagnostic_findings.csv', 'diagnostics'),
        ('atam_comparison.csv', 'atam'),
        ('scenario_performance_targets.csv', 'targets'),
        ('reference_interface_assessment.csv', 'interfaces'),
    ]:
        write_csv(results / filename, tables[key])
    write_report(results / 'r2_reference_architecture_report.md', model, variations, tables)
    for row in tables['requirements']:
        print(f"{row['configuration']} [{row['configuration_evidence_type']}]: {row['coverage']} "
              f"({row['supported_checks']} supported, {row['unsupported_checks']} unsupported, "
              f"{row['unresolved_checks']} unresolved)")
    print('Coverage is computed from recorded criterion reviews; source truth is not automatically verified.')
    print('Structural connections, audit, inventory diagnostics and scenario timing targets are separate from direct coverage. This run performs no simulation.')
    print(f'Results written to: {results.resolve()}')
    return tables


def main(argv=None):
    directory = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--models-directory', type=Path, default=directory / 'models')
    parser.add_argument('--results-directory', type=Path, default=directory / 'results' / 'r2')
    parser.add_argument('--check-only', action='store_true', help='Validate the R2 input model structure without writing result files.')
    args = parser.parse_args(argv)
    try:
        run(args.models_directory, args.results_directory, args.check_only)
        return 0
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(f'R2 reference assessment stopped: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
