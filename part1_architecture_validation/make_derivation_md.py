"""Render the current R7 derivation CSV as Markdown.

The CSV is the editable source. Run python make_derivation_md.py to regenerate
the page. Archived proposed-design columns are hidden unless explicitly selected.
"""
import argparse
import csv
import json
import sys
from pathlib import Path

NEEDED = ['check_id', 'assessment_scope', 'R7_requirement_element',
          'source_interaction', 'derivation_rationale', 'applicable_components',
          'evidence_threshold', 'baseline_verdict']
VERDICTS = {'supported', 'unsupported', 'undetermined', 'not_applicable'}
DISPLAY = {'supported': 'supported', 'unsupported': '**unsupported**',
           'undetermined': '**unresolved**', 'not_applicable': 'n/a'}


def cell(value):
    return str(value).replace('|', '\\|').replace('\r', ' ').replace('\n', ' ').strip()


def load_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as file:
        reader = csv.DictReader(file)
        fields, rows = reader.fieldnames, list(reader)
    if not rows or not fields or set(NEEDED) - set(fields):
        raise ValueError('Derivation CSV is empty or lacks required columns.')
    ids = [r['check_id'] for r in rows]
    if len(ids) != len(set(ids)) or any(not i for i in ids):
        raise ValueError('Duplicate or empty criterion ID.')
    return fields, rows


def render(rows, include_archived=False, assessment=None):
    refined = [c for c in rows[0] if 'refined' in c.lower()]
    proposed = [c for c in rows[0] if 'proposed' in c.lower()]
    if len(refined) > 1 or len(proposed) > 1:
        raise ValueError('Ambiguous comparison columns.')
    refined = refined[0] if refined else None
    proposed = proposed[0] if proposed else None
    groups = {name: [] for name in ['direct', 'supplementary', 'diagnostic']}
    for row in rows:
        scope = row['assessment_scope'].strip().lower()
        if scope not in groups:
            raise ValueError(f"Unknown scope for {row['check_id']}: {scope}")
        groups[scope].append(row)
        for field in ['baseline_verdict'] + ([refined] if refined else []):
            if row[field] not in VERDICTS:
                raise ValueError(f"Invalid verdict for {row['check_id']}/{field}")
    if assessment is not None:
        checks = {c['id']: c for c in assessment['checks']}
        if assessment.get('requirement_id') != 'R7' or set(checks) != {r['check_id'] for r in rows}:
            raise ValueError('Derivation IDs differ from the active R7 assessment.')
        required = {i for c in assessment['capabilities'] for i in c['mandatory_checks']}
        supplementary = set(assessment.get('supplementary_flow_checks', []))
        for row in rows:
            check = checks[row['check_id']]
            scope = 'direct' if check['id'] in required else 'supplementary' if check['id'] in supplementary else 'diagnostic'
            if row['assessment_scope'].lower() != scope:
                raise ValueError(f"Derivation scope differs from assessment: {check['id']}")
            for config, field in [('baseline', 'baseline_verdict')] + ([('C4_C6_star', refined)] if refined else []):
                assessed = check.get('configuration_overrides', {}).get(config, check['assessment'])
                if row[field] != assessed['verdict']:
                    raise ValueError(f"Derivation verdict differs from assessment: {check['id']}/{config}")
    out = ['# R7 criterion derivation', '',
           'Generated from `r7_criterion_derivation.csv`; edit that source and rerun `make_derivation_md.py`.', '',
           'The evidence-threshold column records the current architectural review rule. Thresholds and judgments may be clarified during review; record the reason and provenance of a revision. This page does not assert that revised thresholds were fixed before the original evaluation.', '',
           f"**{len(groups['direct'])} direct criteria** determine direct coverage. **{len(groups['supplementary'])} supplementary audit criteria** and **{len(groups['diagnostic'])} diagnostic {'criterion' if len(groups['diagnostic']) == 1 else 'criteria'}** are reported separately and excluded from direct counts.", '',
           'The active assessment JSON supplies the recorded judgments. The derivation explains their origin and threshold; it is not an additional independent validation.', '']
    preparation = next((r for r in rows if r['check_id'] == 'C4-OBLIGATIONS-PREPARATION'), None)
    if preparation:
        out += [f"The recorded baseline C4-preparation verdict is **{preparation['baseline_verdict']}**. Read it at the evidence threshold below, with assessor provenance and independent-review status from the assessment JSON. A responsibility-allocation finding does not establish algorithm correctness, runtime implementation or unique refinement necessity.", '']
    if proposed:
        out += ['The proposed-design column is retained in the CSV as historical material. It is excluded from the active comparison by default; use `--include-archived-proposed` to display it with an archive label.', '']
    out += ['## Summary', '']
    headers = ['Criterion', 'Scope', 'R7 element', 'Components', 'Baseline']
    if refined:
        headers.append(r'C4\*+C6\*')
    if include_archived and proposed:
        headers.append('Archived proposed model')
    out += ['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join('---' for _ in headers) + ' |']
    for row in rows:
        values = [f"`{cell(row['check_id'])}`", cell(row['assessment_scope']),
                  cell(row['R7_requirement_element']), cell(row['applicable_components']), DISPLAY[row['baseline_verdict']]]
        if refined:
            values.append(DISPLAY[row[refined]])
        if include_archived and proposed:
            values.append(DISPLAY.get(row[proposed], cell(row[proposed])))
        out.append('| ' + ' | '.join(values) + ' |')
    out += ['', '## Criterion by criterion', '']
    for scope, label in [('direct', 'Direct criteria'), ('supplementary', 'Supplementary audit criteria'), ('diagnostic', 'Separate diagnostic criteria')]:
        if not groups[scope]:
            continue
        out += [f'### {label}', '']
        for row in groups[scope]:
            out += [f"#### `{cell(row['check_id'])}` — {cell(row['R7_requirement_element'])}", '',
                    f"- **Components:** {cell(row['applicable_components'])}",
                    f"- **Source interaction:** {cell(row['source_interaction'])}",
                    f"- **Why this is a criterion:** {cell(row['derivation_rationale'])}",
                    f"- **Evidence threshold:** {cell(row['evidence_threshold'])}",
                    f"- **Baseline verdict:** {DISPLAY[row['baseline_verdict']]}"]
            if refined:
                out.append(f"- **Combined refinement verdict:** {DISPLAY[row[refined]]}")
            if include_archived and proposed:
                out.append(f"- **Archived proposed-model verdict:** {DISPLAY.get(row[proposed], cell(row[proposed]))}")
            out.append('')
    return '\n'.join(out) + '\n'


def encode_like(path, text):
    original = path.read_bytes() if path.exists() else b''
    newline = '\r\n' if b'\r\n' in original else '\n'
    encoding = 'utf-8-sig' if original.startswith(b'\xef\xbb\xbf') else 'utf-8'
    return text.replace('\r\n', '\n').replace('\n', newline).encode(encoding)


def main(argv=None):
    directory = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, default=directory/'evidence/r7_criterion_derivation.csv')
    parser.add_argument('--output', type=Path, default=directory/'evidence/r7_criterion_derivation.md')
    parser.add_argument('--assessment', type=Path, default=directory/'models/r7_reference_assessment.json')
    parser.add_argument('--include-archived-proposed', action='store_true')
    args = parser.parse_args(argv)
    try:
        _, rows = load_csv(args.csv)
        assessment = json.loads(args.assessment.read_text(encoding='utf-8-sig')) if args.assessment.is_file() else None
        text = render(rows, args.include_archived_proposed, assessment)
        args.output.write_bytes(encode_like(args.output, text))
        print(f'Wrote {args.output}: {len(rows)} criteria; audit and diagnostics remain separate.')
        return 0
    except (ValueError, KeyError, OSError, TypeError) as error:
        print(f'Derivation generation stopped: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
