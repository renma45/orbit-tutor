# orbit-tutor

[![CI](https://github.com/renma45/orbit-tutor/actions/workflows/ci.yml/badge.svg)](https://github.com/renma45/orbit-tutor/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)

> Astronomy & orbital-mechanics Q&A tutor that returns step-by-step derivations,
> not just final numbers — built around **Xiaomi MiMo's reasoning models**.

Most "ask AI" wrappers collapse a physics question into a one-line answer,
which is useless for students. `orbit-tutor` forces the model to emit a full
structured derivation: given quantities → unknown → approach → numbered steps
with LaTeX expressions → numeric answer with units → physical intuition.
The schema is validated by Pydantic, so a malformed response fails loudly
instead of producing half-baked tables.

## Why MiMo

- **Reasoning-first**: orbital mechanics needs algebraic manipulation
  (vis-viva, Kepler's third law, Hohmann transfers) — MiMo's reasoning
  family handles symbolic-numeric derivations cleanly.
- **Deterministic mode** (`temperature=0`, fixed `seed`) — reproducible
  tutorial output, important for educational use.
- **OpenAI-compatible endpoint** — `mimo-v2.5-pro` slots into the standard
  `openai` SDK, no custom adapters.

## Install

```bash
pip install -e ".[dev]"
```

## Configure

```bash
export ORBIT_BASE_URL="https://api.mimo.xiaomi.com/v1"
export ORBIT_MODEL="mimo-v2.5-pro"
export ORBIT_API_KEY="..."
```

## Usage

```bash
orbit-tutor "What altitude is a geostationary orbit?"
```

Output:

```
╭───────────────────────────────╮
│ Geostationary orbit altitude  │
╰───────────────────────────────╯
Given:
  • Earth GM = 3.986e14 m^3/s^2
  • Sidereal day = 86164 s
Unknown: Geostationary orbit altitude above mean Earth radius
Approach: Use Kepler's third law with synchronous period.

┌───┬─────────────────────────┬────────────────────────────────┬──────────────────────────┐
│ # │ Step                    │ Expression                     │ Note                     │
├───┼─────────────────────────┼────────────────────────────────┼──────────────────────────┤
│ 1 │ Set sidereal period     │ T = 86164 s                    │ One sidereal day...      │
│ 2 │ Apply Kepler's 3rd law  │ a = (GM·T²/(4π²))^(1/3)        │ Solve for semi-major axis│
└───┴─────────────────────────┴────────────────────────────────┴──────────────────────────┘

╭──────────────────────╮
│ 35786 km altitude    │
╰──────────────────────╯
Sync with Earth's rotation requires ~42164 km radius.
```

## Comparison

| Tool          | Step-by-step | Validated schema | Symbolic + numeric |
|---------------|:------------:|:----------------:|:------------------:|
| ChatGPT chat  |     ⚠️       |        ✗         |        ⚠️          |
| Wolfram α     |      ✓       |        ✓         |        ✓           |
| `orbit-tutor` |      ✓       |        ✓         |        ✓           |

Wolfram does formal symbolic math but doesn't explain *why* — `orbit-tutor`
returns the derivation a student would write on paper.

## Roadmap

- [ ] Add ground-track plotter (matplotlib) for orbit visualisation
- [ ] Multi-body Hohmann transfer planner
- [ ] Side-by-side comparison mode (two MiMo model sizes on the same problem)
- [ ] Export to LaTeX worksheet PDF
- [ ] Streaming output for long derivations

## Acknowledgements

- [Xiaomi MiMo](https://huggingface.co/XiaomiMiMo) for the reasoning models
- The orbital-mechanics community for keeping vis-viva alive

## License

MIT — see [LICENSE](LICENSE).
