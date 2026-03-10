# Workspace Map

## Purpose

This file explains where each part of the repository lives and what can break when it changes.

## Top-Level Structure

- [app.py](/c:/Users/mathe/desafiog4/app.py)
  - Main Streamlit entrypoint for the challenge app
- [lead_scorer](/c:/Users/mathe/desafiog4/lead_scorer)
  - Core Python scoring logic
- [tests](/c:/Users/mathe/desafiog4/tests)
  - Automated validation for the Python app
- [data](/c:/Users/mathe/desafiog4/data)
  - Bundled CSV dataset used by the app
- [results](/c:/Users/mathe/desafiog4/results)
  - Generated outputs from the current pipeline snapshot
- [docs](/c:/Users/mathe/desafiog4/docs)
  - Root engineering and process documentation
- [web-interface](/c:/Users/mathe/desafiog4/web-interface)
  - TypeScript interface aligned with the same scoring logic
- [submissions/matheus-souza](/c:/Users/mathe/desafiog4/submissions/matheus-souza)
  - Submission package with curated docs and isolated solution copy
- [devaios-clean-ai](/c:/Users/mathe/desafiog4/devaios-clean-ai)
  - AI tooling, skills and CLI experiments kept outside the runtime path

## Change Impact

- Change Python scoring rules:
  - impacts [lead_scorer](/c:/Users/mathe/desafiog4/lead_scorer)
  - should be followed by `pytest`
- Change the TypeScript interface:
  - impacts [web-interface/src](/c:/Users/mathe/desafiog4/web-interface/src)
  - should be followed by `npm run build`
- Change bundled CSV files:
  - impacts both the Python app and the web interface
- Change docs under [submissions](/c:/Users/mathe/desafiog4/submissions):
  - impacts submission narrative only
  - should not affect runtime
