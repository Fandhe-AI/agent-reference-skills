---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/dtmf
---

# Dialogflow CX DTMF

You can enable and configure DTMF (Dual-tone multi-frequency signaling) for telephony integrations. When enabled, end-user telephone key-presses are converted to text and processed as end-user input, either as the plain keypress characters (`12*34#`) or through regular expressions for more complicated sequences.

## Signature / Usage

DTMF is enabled at the agent, flow, page, or parameter level and applies to everything within that scope. The advanced speech settings page also lists DTMF for playbooks and playbook handler fulfillments (see [advanced-speech.md](./advanced-speech.md)). For an agent: **Agent settings** > **Speech and IVR** tab > select **Enable DTMF** at the bottom > set **Finish digit**, **Interdigit timeout duration**, **Endpointing timeout duration**. Lower-level settings override upper-level ones. To enable it on a form parameter, set **`dtmf`** to **`Required`** in the parameter's settings.

DTMF patterns (optional, separate from enabling DTMF) map keypress sequences or regular expressions to intents or entity entries: on an intent use the **DTMF pattern** box (Manage > Intents); on an entity type use the **DTMF settings** column (select **Allow DTMF pattern** under **Advanced settings** if the column is hidden).

For regexp entities used for numeric entry, the DTMF pattern of each entry stays empty so that the raw digits match the regular expression. Examples of regular expressions for digit sequences, from the speech adaptation page:

```text
\d{2,8}
^[0-9]+$
2[0-9]{7}
[2-9]\d{2}[0-8]{3}\d{4}
```

## Options / Props

### System entity rule (enabled by default when DTMF is enabled)

| Type name | DTMF pattern | Example |
|-----------|--------------|---------|
| `sys.percentage` | any integer number | 29 -\> 29% |
| `sys.temperature` | any integer number | 30 -\> 30C or 30F |
| `sys.phone-number` | any digit sequence | 4081111111 |
| `sys.date` | (depending on locale) MMDDYYYY (en-us) or YYYYMMDD | 10012023 -\> 10-01-2023, 20231001 -\> 2023-10-01 |
| `sys.zip-code` | any digit sequence | 94043 |
| `sys.number` | digit sequence with period represented by '\*' key | 123 -\> 123, 123\*45 -\> 123.45 |
| `sys.cardinal` | any digit sequence | 12345 |
| `sys.number-integer` | any digit sequence | 12345 |
| `sys.number-sequence` | any digit sequence | 12345 |
| `sys.ordinal` | any digit sequence | 12345 |

## Notes

### Settings

- Finish digit: keypress that immediately terminates DTMF input; commonly `#`. It is not included in the converted input (`123#` becomes `123`).
- Disable speech detection: the agent ignores speech and uses DTMF-only input mode.
- Interdigit timeout duration: if the pause between keypresses is longer, DTMF processing is aborted and the unconverted sequence so far is provided as input (likely a no-match event). Set in seconds in the console.
- Endpointing timeout duration: after a match, how long to wait for more input before ending detection (variable-length sequences such as unbounded numbers); after it expires the currently matched sequence is converted normally.

### Matching rules

- Matching is checked against DTMF patterns on intents, DTMF patterns on custom entity entries, and system entity types (enabled by default when DTMF is enabled globally).

### Other notes

- Use DTMF patterns to trigger an intent for a specific key sequence (for example `9` to reach an agent) or to select among predefined entity values (`1` small, `2` medium, `3` large). Do not use them to collect arbitrary numeric values (account numbers, phone numbers, PINs) with system entities or regular expression entities: callers enter digits directly and Dialogflow converts them to text. For regexp entities used for numeric entry, leave the DTMF pattern empty for each entry (and delete any previously entered pattern) so raw digits match the regular expression.
- Test in the console simulator: **Test Agent** > **+** next to **Talk to agent** > **DTMF**, enter the pattern and finish digit, check **Send new DTMF input**, click **Send**.
- If a `StreamingDetectIntent` client intercepts out-of-band DTMF digits, see the stream handling note in [advanced-speech.md](./advanced-speech.md).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/dtmf (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/advanced-speech (DTMF availability by level, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/speech-adaptation

## Related

- [advanced-speech.md](./advanced-speech.md)
- [speech-adaptation.md](./speech-adaptation.md)
- [phone-gateway.md](./phone-gateway.md)
