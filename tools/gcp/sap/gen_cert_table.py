"""SAP 認定マシンタイプの表を sap_certification_data.json から Markdown に起こす。

入力: sap-certifications の iframe が読む JSON（2026-12-01 取得）と、同 iframe の HTML に書かれた
コード → 表示名の対応（下の LABELS。frame の HTML から写した）。出力: 2 つの Markdown 断片
（全マシンタイプの表 / SAP HANA の認定条件の表）。JSON の `// LINT...` キー（社内パス）は出さない。
"""
import json, sys

LABELS = {  # sap-certifications の frame HTML の対応表（verbatim）
    'gcnv': 'Google Cloud NetApp Volumes (Premium or Extreme service level)',
    'hdb': 'Hyperdisk Balanced', 'hdx': 'Hyperdisk Extreme', 'pdb': 'Balanced Persistent Disk',
    'pds': 'Standard Persistent Disk', 'pdssd': 'SSD Persistent Disk',
    'sap_business_one_on_hana': 'SAP Business One with SAP HANA', 'sap_hana': 'SAP HANA',
    'sap_netweaver': 'SAP NetWeaver',
}


def cell(s):
    return str(s).replace('|', '\\|').replace('*', '\\*').replace('_', '\\_')


def note_text(v):
    """JSON の notes は文字列・文字列の配列・"None" の 3 形がある。配列は "; " で連結し、"None" は空にする。"""
    if isinstance(v, list):
        return '; '.join(str(x) for x in v if str(x).strip())
    return '' if v in (None, 'None') else str(v)


def rng(m, k):
    return f"{m[k]}–{m[k + '_max']}" if k + '_max' in m else str(m[k])


def main(src, out_all, out_hana):
    d = json.load(open(src, encoding='utf-8'))
    ms = d['machines_data']
    unknown = {c for m in ms for c in m['supported_disk_types'] + m['sap_certifications']
               + [b for h in m['hana_specifications'] for b in h['certified_block_storage']]} - set(LABELS)
    if unknown:
        sys.exit(f'unknown codes: {sorted(unknown)}')
    L = ['| Machine type | Family | Series | vCPUs | Memory (GB) | CPU platforms | Certified SAP solutions | Supported disk types |',
         '| --- | --- | --- | --- | --- | --- | --- | --- |']
    notes = []
    for m in ms:
        L.append('| ' + ' | '.join([
            f"`{m['machine_type']}`", cell(m['family']), cell(m['series']), rng(m, 'vcpus'), rng(m, 'memory_gb'),
            cell(', '.join(m['cpu_platforms'])), ', '.join(LABELS[c] for c in m['sap_certifications']),
            ', '.join(LABELS[c] for c in m['supported_disk_types'])]) + ' |')
        for k in ('netweaver_notes',):
            for n in m.get(k, []):
                notes.append(f"- `{m['machine_type']}` (SAP NetWeaver): {n}")
        if 'hana_vcpus' in m:
            notes.append(f"- `{m['machine_type']}` (SAP HANA): vCPUs {rng(m, 'hana_vcpus')}, memory (GB) "
                         f"{rng(m, 'hana_memory_gb')}, CPU platforms {', '.join(m['hana_cpu_platforms'])}")
    H = ['| Machine type | SAP HANA application type | Sizing method | Certified block storage | Notes |',
         '| --- | --- | --- | --- | --- |']
    for m in ms:
        for h in m['hana_specifications']:
            H.append('| ' + ' | '.join([f"`{m['machine_type']}`", cell(h['hana_application_type']),
                                        cell(h['sizing_method']),
                                        ', '.join(LABELS[c] for c in h['certified_block_storage']),
                                        cell(note_text(h['notes'])) or '—']) + ' |')
    open(out_all, 'w', encoding='utf-8').write('\n'.join(L) + '\n\n' + '\n'.join(notes) + '\n')
    open(out_hana, 'w', encoding='utf-8').write('\n'.join(H) + '\n')
    print(f'machines {len(ms)} hana-rows {len(H) - 2} notes {len(notes)}')


if __name__ == '__main__':
    main(*sys.argv[1:4])
