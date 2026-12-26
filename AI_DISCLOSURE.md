# AI disclosure

This work was carried out by one independent researcher (Damjan Žakelj) together with several AI systems. The ideas and the thinking about the problem are the author's: the approach, key observations, which steps to pursue, and the verification rules. The mathematical development, code, certificates and verification runs were done by AI systems under his direction.

| System | Role |
|---|---|
| OpenAI models in long-running windows ("Astra", "Sence") | main chain (`chain/`) |
| OpenAI Codex | second program for the 361 grids (`independent/K_second_program`), written from the statement without the first program |
| Anthropic Claude, coordinating window | review, reruns, recount, preparation of prompts and of this package, draft of the paper |
| Anthropic Claude, separate sessions | referee passes G and R, tests T, blind attempts A, B, C |
| Google Gemini ("Carbon") | early suggestions and comparison data that the main-chain windows read; not used for the checks reported here |
| xAI Grok | one blind attempt at the closing step, undecided |

The separate sessions had no access to the development repository. The sessions for blind attempts saw only the prompt; the referees saw the package. Some sessions switched between model versions during the work; this is recorded in their reports.

Undecided attempts are published with the rest. An undecided attempt is neither a confirmation nor a counterexample.
