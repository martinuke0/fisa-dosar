# fisa-dosar

Field checklist for a prosumer file: pass the documents you already have, get back what is still missing and who has to bring it.

## Pe scurt

Înainte de drum, treci actele pe care clientul le are deja. Primești ce lipsește și cine trebuie să aducă hârtia.

Câmpul `present` poate fi gol: înseamnă că nu ai nimic încă. Operatorul nu poate lipsi, altfel nu știi cui îi adresezi cererea.

Delgaz Grid, DEER și Rețele Electrice sunt în config. Alt distribuitor: adaugi o cheie și un nume, nu copiezi programul.

În textul unui act, `{operator}` se înlocuiește cu numele din listă, ca să scrie „către DEER”, nu un loc gol.

Fiecare rând are un `id` stabil (`ci`, `bill`, `req`…), un `who` (Client, Tu, După montaj) și eticheta pe care o citești în teren.

Lista acoperă buletinul și factura, cererea, schema, fișele tehnice, autorizația ANRE, apoi PIF, certificatul de racordare și contractul de prosumator.

Contractul de prosumator se semnează cu furnizorul, nu cu distribuitorul. Fișa îți amintește asta ca să nu trimiți omul la ghișeul greșit.

Nu e formularul oficial al distribuitorului. E o listă de teren ca să nu mai faci un drum pentru un act uitat.

## Cum îl arăți

```bash
PYTHONPATH=src python -m fisa_dosar examples/sample.json
```

Tastezi `examples/sample.json`: operator `deer`, ai deja buletinul și factura.

Înapoi vin `2` acte din `14`, cu cererea către DEER.

Îi spui să schimbe operatorii și lista din `config/default.json`, nu codul.

## Problem

A prosumer file is a stack from three sides: what the client already has at home, what you draw up, and what exists only after commissioning. The distributors ask for the same core, with their own name on the connection request. People work from a photo of last month's stack. The ANRE licence stays in the van. The client is sent to the distributor for a contract the supplier signs.

The name of the distributor is config. The list is one list. Another firm, or another county, edits the JSON. The program stays.

## What you get

One JSON object on stdout. Text inside it stays Romanian, because the labels come from config.

`operator` is the display name, not the short key you typed. `have` is how many rows are already in the file. `total` is how many rows the config lists. `missing` is the rows you do not have yet, in the same order as the config. `items` is every row, with `have` true or false.

Each row has `id`, `who`, `label` and `have`. `who` is copied as written (`Client`, `Tu`, `După montaj` in the file shipped here). It is not a role the program interprets. An id you put in `present` that is not on the list does not create a row. The battery row is always listed; its label says it applies only if a battery is part of the job. Nothing is dropped because of the job type.

`present` may be empty or omitted. Then `have` is 0 and `missing` is the full list. That is a valid file, exit 0.

## Run

From the repo root, without installing:

```bash
PYTHONPATH=src python -m fisa_dosar examples/sample.json
PYTHONPATH=src python -m fisa_dosar < examples/sample.json
PYTHONPATH=src python -m unittest discover -s tests
```

`make run` prints the sample. `make test` runs the unit tests.

The input is one JSON object.

| Field | Required | What it does |
| --- | --- | --- |
| `operator` | yes | Short key, a non-empty string. Looked up in `operators`. Missing, blank, or not a string is exit 2. |
| `present` | no | List of `id` values you already have. Omit it or pass `[]`. Both mean nothing is in the file yet. |
| `operator_name` | no | Display name used instead of the map. Use it for a distributor you have not added to config yet. |

Config is the first file that exists: `--config PATH`, then `./config/default.json`, then `config/default.json` beside a source checkout. After `pip install .`, run from the repo root, or pass `--config`. Stdlib only. Python 3.11+. No account, no server.

## Configure

`config/default.json` has two keys. Both are required by the checklist. No other config key is read.

### `operators`

Object. Each key is the short `operator` you pass on the command line. Each value is the name printed in the result and substituted for `{operator}` in labels.

| Key | Display name |
| --- | --- |
| `delgaz` | Delgaz Grid |
| `deer` | DEER |
| `retele` | Rețele Electrice |

If the key is not in this map and the input has no `operator_name`, the name falls back to the word `distribuitorul`. Add a county by adding a key. Do not copy the program.

### `items`

Array of checklist rows, in the order you want them read back. The shape of each object:

| Field | What it does |
| --- | --- |
| `id` | Stable identifier. `present` matches this string exactly. Do not rename an id that old files still send. |
| `who` | Who brings the paper. Free text, echoed on the row. The shipped list uses `Client`, `Tu` and `După montaj`. |
| `label` | Sentence shown to the installer. If it contains the placeholder `{operator}`, that placeholder is replaced with the display name (`operator_name`, or the `operators` value, or `distribuitorul`). Other text is left as written. |

Every row shipped in `config/default.json`:

| `id` | `who` | `label` | Why it is on the list |
| --- | --- | --- | --- |
| `ci` | Client | Carte de identitate, același nume ca pe factura de energie | Identitate. Numele trebuie să fie cel de pe factura de energie. |
| `bill` | Client | Factură de energie din ultimele 6 luni, același loc de consum | Dovada locului de consum, nu o factură veche de la altă adresă. |
| `own` | Client | Drept de proprietate sau de folosință pe imobil | Actul din care reiese că poate monta pe imobilul acela. |
| `supply` | Client | Contractul cu furnizorul de energie | Contractul de furnizare, nu cererea către distribuitor. |
| `req` | Tu | Cerere de racordare către {operator} | Cererea. `{operator}` devine numele afișat al distribuitorului. |
| `sld` | Tu | Schemă monofilară | Schema instalației, făcută de tine. |
| `inv` | Tu | Fișă tehnică invertor | Datasheet-ul invertorului. |
| `mod` | Tu | Fișă tehnică panouri | Datasheet-ul panourilor. |
| `ce` | Tu | Declarație de conformitate | Declarația de conformitate a echipamentelor. |
| `anre` | Tu | Autorizație ANRE a electricianului care semnează | Autorizația omului care semnează, nu a firmei în general. |
| `bat` | Tu | Dacă intră baterie: omologare și compatibilitate cu invertorul | Rândul rămâne mereu în listă. Se aplică doar dacă în lucrare intră și baterie. |
| `pif` | După montaj | Proces-verbal de punere în funcțiune | După ce sistemul chiar pornește, nu înainte de drum. |
| `cert` | După montaj | Certificat de racordare actualizat | Certificatul nou, după punerea în funcțiune. |
| `prosumer` | După montaj | Contract de prosumator semnat cu furnizorul, nu cu distribuitorul | Furnizorul semnează contractul de prosumator. Distribuitorul nu. |

## Example

`examples/sample.json` is a DEER file that already has the identity card (`ci`) and a recent bill (`bill`). Twelve rows are still missing. The connection request is filled in as „Cerere de racordare către DEER” because `{operator}` was replaced with the display name of `deer`.

Input, `examples/sample.json`:

```json
{
  "operator": "deer",
  "present": [
    "ci",
    "bill"
  ]
}
```

Output, `examples/sample.out.json`, produced by this tool:

```json
{
  "operator": "DEER",
  "have": 2,
  "total": 14,
  "missing": [
    {
      "id": "own",
      "who": "Client",
      "label": "Drept de proprietate sau de folosință pe imobil",
      "have": false
    },
    {
      "id": "supply",
      "who": "Client",
      "label": "Contractul cu furnizorul de energie",
      "have": false
    },
    {
      "id": "req",
      "who": "Tu",
      "label": "Cerere de racordare către DEER",
      "have": false
    },
    {
      "id": "sld",
      "who": "Tu",
      "label": "Schemă monofilară",
      "have": false
    },
    {
      "id": "inv",
      "who": "Tu",
      "label": "Fișă tehnică invertor",
      "have": false
    },
    {
      "id": "mod",
      "who": "Tu",
      "label": "Fișă tehnică panouri",
      "have": false
    },
    {
      "id": "ce",
      "who": "Tu",
      "label": "Declarație de conformitate",
      "have": false
    },
    {
      "id": "anre",
      "who": "Tu",
      "label": "Autorizație ANRE a electricianului care semnează",
      "have": false
    },
    {
      "id": "bat",
      "who": "Tu",
      "label": "Dacă intră baterie: omologare și compatibilitate cu invertorul",
      "have": false
    },
    {
      "id": "pif",
      "who": "După montaj",
      "label": "Proces-verbal de punere în funcțiune",
      "have": false
    },
    {
      "id": "cert",
      "who": "După montaj",
      "label": "Certificat de racordare actualizat",
      "have": false
    },
    {
      "id": "prosumer",
      "who": "După montaj",
      "label": "Contract de prosumator semnat cu furnizorul, nu cu distribuitorul",
      "have": false
    }
  ],
  "items": [
    {
      "id": "ci",
      "who": "Client",
      "label": "Carte de identitate, același nume ca pe factura de energie",
      "have": true
    },
    {
      "id": "bill",
      "who": "Client",
      "label": "Factură de energie din ultimele 6 luni, același loc de consum",
      "have": true
    },
    {
      "id": "own",
      "who": "Client",
      "label": "Drept de proprietate sau de folosință pe imobil",
      "have": false
    },
    {
      "id": "supply",
      "who": "Client",
      "label": "Contractul cu furnizorul de energie",
      "have": false
    },
    {
      "id": "req",
      "who": "Tu",
      "label": "Cerere de racordare către DEER",
      "have": false
    },
    {
      "id": "sld",
      "who": "Tu",
      "label": "Schemă monofilară",
      "have": false
    },
    {
      "id": "inv",
      "who": "Tu",
      "label": "Fișă tehnică invertor",
      "have": false
    },
    {
      "id": "mod",
      "who": "Tu",
      "label": "Fișă tehnică panouri",
      "have": false
    },
    {
      "id": "ce",
      "who": "Tu",
      "label": "Declarație de conformitate",
      "have": false
    },
    {
      "id": "anre",
      "who": "Tu",
      "label": "Autorizație ANRE a electricianului care semnează",
      "have": false
    },
    {
      "id": "bat",
      "who": "Tu",
      "label": "Dacă intră baterie: omologare și compatibilitate cu invertorul",
      "have": false
    },
    {
      "id": "pif",
      "who": "După montaj",
      "label": "Proces-verbal de punere în funcțiune",
      "have": false
    },
    {
      "id": "cert",
      "who": "După montaj",
      "label": "Certificat de racordare actualizat",
      "have": false
    },
    {
      "id": "prosumer",
      "who": "După montaj",
      "label": "Contract de prosumator semnat cu furnizorul, nu cu distribuitorul",
      "have": false
    }
  ]
}
```

## Deploy

From the repo root, into a virtualenv:

```bash
python -m venv .venv
source .venv/bin/activate
pip install .
fisa-dosar examples/sample.json
```

Image, same config baked in from the build context. The process starts as `fisa-dosar`:

```bash
docker build -t fisa-dosar .
docker run --rm fisa-dosar examples/sample.json
```

No third-party Python packages. `pip install .` only needs setuptools to build the package.

Deploying this for a paying client needs a commercial license; evaluation and private customization are free. See LICENSE.

## Exit codes

| Code | Stream | Meaning |
| --- | --- | --- |
| 0 | stdout | The result JSON, and nothing else. |
| 2 | stderr | Bad input. One JSON object, `{"error":"..."}`, and no traceback. |

Exit 2 covers JSON that does not parse, a JSON value that is not an object, an unreadable file, and a missing, blank, or non-string `operator`. An empty `present`, or no `present` at all, is exit 0. A config that is missing or is not JSON is also exit 2, with `error` set, so a bad path does not dump a stack trace.

## What this is not

Not the distributor's official form, and not a connection approval. Delgaz, DEER, Rețele Electrice, or whoever you add in config, each keep their own blank. This is a field checklist so the stack you carry is the stack you meant to collect. It does not submit anything.

## Suită

- [fisa-apel](https://github.com/martinuke0/fisa-apel)
- [fisa-oferta](https://github.com/martinuke0/fisa-oferta)
- [fisa-baterie](https://github.com/martinuke0/fisa-baterie)
- [fisa-dosar](https://github.com/martinuke0/fisa-dosar)
- [fisa-compat](https://github.com/martinuke0/fisa-compat)
- [fisa-teren](https://github.com/martinuke0/fisa-teren)
- [fisa-an](https://github.com/martinuke0/fisa-an)
- [fisa-mesaj](https://github.com/martinuke0/fisa-mesaj)
- [fisa-service](https://github.com/martinuke0/fisa-service)
- [fisa-lucrari](https://github.com/martinuke0/fisa-lucrari)
