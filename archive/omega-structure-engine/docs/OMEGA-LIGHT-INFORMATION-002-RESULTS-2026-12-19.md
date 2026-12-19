# OMEGA-LIGHT-INFORMATION-002 — Equal-energy spectral-phase test
Date: 2026-12-19
Status: **SUPPORTED WITHIN THE SPECIFIED MODEL**

## Question
Can changing only the spectral phase of a light pulse change the final material state while keeping its spectral intensity and integrated field intensity fixed?

## Model
A two-level system begins in its ground state and is driven by a prescribed coherent classical pulse. The rotating-frame Hamiltonian is
H(t) = [[-Δ/2, Ω*(t)/2], [Ω(t)/2, Δ/2]],
with dimensionless detuning Δ = 0.45.

The field spectrum is
A_C(ω) = exp[-ω²/(2σ²)] exp[i C ω²], σ = 0.8.
The chirp parameter C changes spectral phase only. Therefore |A_C(ω)|² is identical for every run. By Parseval's relation, integrated |Ω(t)|² is also identical. Six values C = 0, 0.5, 1, 2, 4, 8 were tested.

## Results
| Spectral chirp C | Final excited-state population | Integrated field intensity |
|---:|---:|---:|
| 0 | 0.814866 | 19.940106 |
| 0.5 | 0.780127 | 19.940106 |
| 1 | 0.782757 | 19.940106 |
| 2 | 0.956211 | 19.940106 |
| 4 | 0.995520 | 19.940106 |
| 8 | 0.999825 | 19.940106 |

The spectral magnitude is identical by construction. State norm remains 1 to numerical precision. Four automated tests cover equal spectral magnitude, equal fluence, phase-dependent material response, and norm conservation.

## Decision
**H1 supported within this model.** Spectral phase alone changes the final material response for this detuned, coherently driven two-level system, despite equal spectral intensity and integrated field intensity.

## Physical interpretation
This is a coherent-control effect: phase changes temporal interference and the path through the material's state space. It does not show that information creates energy. The classical field is prescribed and its source reservoir is not modelled; the energy balance of a closed source-plus-matter system remains to be implemented.

## Relation to existing physics
Phase-shaped ultrafast pulses and coherent control are established areas of quantum optics and molecular physics. The result is not new by itself. It is a controlled numerical demonstration of a known physical principle in a minimal model.

## Ω status
The phrase “light-information” can be operationalized, for this test, as spectral phase structure of the electromagnetic field. This is a useful candidate variable, not evidence for a new independent substance or universal law. Ω would need a distinct prediction beyond standard coherent-control theory to gain explanatory novelty.

## Next falsification test
Repeat with (a) an incoherent initial material state, (b) a resonant two-level system, and (c) a three-level material with competing pathways. Include an explicit field/source energy reservoir and compare matter-energy gain against field-energy loss.
