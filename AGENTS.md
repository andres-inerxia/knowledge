# Inerxia help center: how to write it

Readers are ISP staff (cashiers, customer success, managers) and the docs assistant that answers them.
Pages are in Spanish. These instructions are in English; follow them in every page.

Run `mint instructions` before Mintlify-specific work (CI, publishing, MCP, assistant settings).

## How the assistant reads the docs

The search behind the web assistant and the MCP (`https://inerxia.mintlify.app/mcp`) returns
**sections**, not pages: one `##` section at a time. Write so that every section answers on its own.

- Each section repeats the name of the setting it talks about. Never "esto" or "ahí" pointing to
  another section.
- A limit always comes with its alternative, in the same sentence: "X no se puede; para lograrlo,
  haz Y".
- Questions are written in the client's words, with the answer next to them ("«El cliente pagó y
  sigue sin internet» → …"). Add the phrases clients really use to `keywords`.
- When a client phrase can mean two settings («cobro el 5»), say so and say what to ask.

## Page shape

1. First paragraph: what it is or does, in one or two sentences. It starts with the result.
2. `## Paso a paso`: numbered, one click or action per step, with the exact path
   (`**Cobros** › «Calendario»`).
3. `## Ejemplo`: a real case with date, code or name, and amount (`$73.043`, dot for thousands).
4. `## Ten en cuenta`: at most 3 one-line bullets.
5. `## Lo que no se puede, y qué hacer`: when there is a limit clients run into.
6. `## Preguntas frecuentes`: client question → one-line answer.

About 250 words per page. If it does not fit, split it into two pages.
A diagram only if it saves text, in two versions: `<div className="hidden md:block">` with
`flowchart LR` and `<div className="md:hidden">` with `flowchart TD`.

## Words

- Screen and button names go between « » and are copied from the platform's Spanish texts
  (`app_ui-yarvis_ai/src/shared/locales/es` on `origin/main`). Never invent one.
- Menu entries in bold: **Contratos**, **Caja**, **Cobros**.
- Short sentences. No technical language: no API, endpoint, error code, table or provider name.
- Rules come from the code (`yumeru-backend`), not from memory.
- Scenario pages (`reglas/ciclo-de-cobro`) are the entry point; screen pages link to them.
  Client phrases and what they mean in Inerxia live in `glosario.mdx`.

## Before publishing

1. `mint broken-links` with no errors.
2. `python3 evals/run.py --verbose`: the question bank in `evals/preguntas.json` runs against the
   live MCP. Add every question a client asked that the docs answered badly, with the page and the
   fact that answers it. The search index updates a minute or two after the deploy.
3. Commit in English, push to `main`, wait for the "Mintlify Deployment" check to be green.
