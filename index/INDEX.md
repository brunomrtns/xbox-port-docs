# INDEX — Biblioteca técnica Xbox/Windows/GPU

Ponto de entrada único. Toda sessão futura começa aqui.
Originais intactos em `raw/` — nunca modificar. Markdown em `md/`.

---

## 1. HotChips2020_GPU_Microsoft_Jeff_Andrews_v2.pdf
- **URL**: https://hc32.hotchips.org/assets/program/conference/day1/HotChips2020_GPU_Microsoft_Jeff_Andrews_v2.pdf
- **Tipo**: deck de slides (29 páginas) — Microsoft, Jeff Andrews & Mark Grossman
- **MD**: `md/HotChips2020_GPU_Microsoft_Jeff_Andrews_v2.md`
- **Resumo**: O mapa geral do Xbox Series X. CPU 8x Zen2 @3.8GHz (3.6 c/ SMT), GPU RDNA2 custom 12 TFLOPS 52 CUs @1.825GHz, 16GB GDDR6 dividida em 10GB high-bandwidth (560GB/s) + 6GB low (336GB/s), SSD proprietário "Velocity Architecture" com decompress hardware, DirectStorage, Sampler Feedback Streaming. É a fonte primária de por que a memória é unificada e por que o port no PC paga copy-back.
- **Conceitos-chave**: memória unificada, GDDR6 320-bit, Zen2, RDNA2, Velocity Architecture, DirectStorage, Sampler Feedback Streaming, mesh shading, DXR, VRS.

## 2. rdna2-shader-instruction-set-architecture.pdf
- **URL**: https://gpuopen.com/download/rdna2-shader-instruction-set-architecture.pdf (espelho: https://docs.amd.com/v/u/en-US/rdna2-shader-instruction-set-architecture)
- **Tipo**: guia de ISA (ISA manual)
- **MD**: `md/rdna2-shader-instruction-set-architecture.md`
- **Resumo**: Referência completa do conjunto de instruções RDNA2 — o que os shaders do GTA VI executam no Xbox. Cobre wave32/wave64, exec masks, LDS, buffer ops, instruções de memória. Essencial para entender por que a tradução wave64→wave32 (NVIDIA) é o gargalo do port.
- **Conceitos-chave**: wave32, wave64, exec mask, LDS, VGPR, SALU, buffer load/store, FLAT vs global, interp, derivative ops.

## 3. AMD’s RDNA 2 Shooting For the Top.txt
- **URL**: https://chipsandcheese.com/p/amds-rdna-2-shooting-for-the-top
- **Tipo**: artigo técnico
- **MD**: `md/AMD’s_RDNA_2_Shooting_For_the_Top.md`
- **Resumo**: Análise da arquitetura RDNA2 do ponto de vista de jogos — como a AMD escalou compute, adicionou ray tracing, e o que muda vs GCN. Útil pra entender as capacidades que o port precisa emular no PC.
- **Conceitos-chave**: compute units, ray tracing hardware, LDS, wave ops, cache hierarchy RDNA2.

## 4. DirectX-Specs.txt (DRED)
- **URL**: https://microsoft.github.io/DirectX-Specs/d3d/DeviceRemovedExtendedData.html
- **Tipo**: spec oficial Microsoft (D3D12 DRED)
- **MD**: `md/DirectX-Specs.md`
- **Resumo**: Device Removed Extended Data — como o D3D12 reporta por que o device GPU morreu (breadcrumbs, page faults). É a ferramenta oficial pra diagnosticar "device removed" (o card loss). O port tem `VICTORY_D3D12_DRED=1` pra isso.
- **Conceitos-chave**: DRED, device removed, breadcrumbs, GPU page fault, auto breadcrumbs, Watson report.

## 5. Feature Xbox Series X silicon the H.txt
- **URL**: https://www.digitalfoundry.net/articles/digitalfoundry-2020-xbox-series-x-silicon-hot-chips-analysis
- **Tipo**: artigo/análise jornalística
- **MD**: `md/Feature_Xbox_Series_X_silicon_the_H.md`
- **Resumo**: Breakdown do silício do Xbox Series X a partir do mesmo deck HotChips — mais acessível que o PDF, com interpretação. Confirma clocks travados (sem boost), 8 núcleos Zen2, 52 CUs, GDDR6 10GB+6GB.
- **Conceitos-chave**: clocks locked, Zen2, RDNA2 dual CU, GDDR6 interleave, SSD Velocity.

## 6. Sem título.txt → HAGS
- **URL**: https://devblogs.microsoft.com/directx/hardware-accelerated-gpu-scheduling
- **Tipo**: post técnico Microsoft
- **MD**: `md/Sem_título.md`
- **Resumo**: Hardware-Accelerated GPU Scheduling — novo scheduler do WDDM que deixa a GPU agendar trabalho sozinha em vez do CPU. Relevante pra latência de submit; o port pode se beneficiar de HAGS ligado no Windows.
- **Conceitos-chave**: HAGS, WDDM GPU scheduler, command scheduling, preemption.

## 7. Xbox Series X A Closer Look at the.txt
- **URL**: https://news.xbox.com/en-us/2020/03/16/xbox-series-x-tech
- **Tipo**: anúncio oficial Xbox
- **MD**: `md/Xbox_Series_X_A_CloserLook_at_the.md` (nome real: `Xbox_Series_X_A_Closer_Look_at_the.md`)
- **Resumo**: Anúncio de specs do Xbox Series X — 12 TFLOPS, SSD, Quick Resume, Smart Delivery. Contexto de produto, menos técnico que HotChips mas confirma números oficiais.
- **Conceitos-chave**: Quick Resume, Smart Delivery, specs oficiais, Velocity Architecture (menção).

## 8. dddd.txt → DirectStorage portal
- **URL**: https://learn.microsoft.com/en-us/windows/win32/dstorage/dstorage-portal
- **Tipo**: doc portal Microsoft
- **MD**: `md/dddd.md`
- **Resumo**: DirectStorage — API pra usar NVMe SSD a vários GB/s com overhead mínimo de CPU. O port implementa isso (`victory_hle::modules::dstorage`). Essencial pra entender como o jogo stream textures no console vs PC.
- **Conceitos-chave**: DirectStorage, NVMe, GB/s reads, CPU overhead, dstorage API.

## 9. httpslearn.microsoft.comen-uswindow.txt → TDR
- **URL**: https://learn.microsoft.com/en-us/windows-hardware/drivers/display/timeout-detection-and-recovery
- **Tipo**: doc Microsoft WDDM
- **MD**: `md/httpslearn.microsoft.comen-uswindow.md`
- **Resumo**: **O fix do card loss.** TDR = Timeout Detection & Recovery — Windows reseta o driver se GPU demora >TdrDelay (default 2s). Frames do port chegam a 2.8s → device removed. Fix: registry `TdrDelay=60` + reboot (já aplicado nesta máquina).
- **Conceitos-chave**: TDR, TdrDelay, TdrDdiDelay, device removed, WDDM, GPU hang, preemption.

---

## Fontes baixadas (sources/)
- `gdk-repo.html` — https://github.com/microsoft/GDK
- `directx-specs-repo.html` — https://github.com/microsoft/DirectX-Specs
- `xbox-docs-portal.html` — https://learn.microsoft.com/en-us/xbox/
- `tdr-registry-keys.html` — https://learn.microsoft.com/en-us/windows-hardware/drivers/display/tdr-registry-keys
- `dred-api.html` — https://learn.microsoft.com/en-us/windows/win32/api/d3d12/ns-d3d12-d3d12_device_removed_extended_data1
- `directstorage-gdk.html` — https://learn.microsoft.com/en-us/gaming/gdk/docs/features/console/storage/directstorage/directstorage-overview?view=gdk-2610
- `workgraphs-spec.html` — https://microsoft.github.io/DirectX-Specs/d3d/WorkGraphs.html
- **Lote 3 (memória/ReBAR/residency):**
- `d3d12-gpu-upload-heaps.html` — spec oficial: ReBAR expõe VRAM via `D3D12_HEAP_TYPE_GPU_UPLOAD` / `L1+WRITE_COMBINE`
- `resizable-bar-support.html` — suporte WDDM a ReBAR (CPUVisible segment)
- `gpu-segments.html` — segmentos de memória do VidMm
- `cpu-host-aperture.html` — CPU host aperture (BAR programável sem ReBAR)
- `d3d12-residency.html` — MakeResident/Evict/SetResidencyPriority
- `d3d12-memory-strategies.html` — estratégias de memória D3D12
- `d3d12-suballocation.html` — suballocação dentro de heaps
- `sampler-feedback-spec.html` — spec D3D12 Sampler Feedback (= SFS do Xbox em PC)
- `meshshader-spec.html` — spec D3D12 Mesh Shaders
- `directstorage-devguidance.md` — DeveloperGuidance oficial DirectStorage (GitHub raw)
- `directstorage-1.1.html` — DirectStorage 1.1: GPU decompression (GDeflate)
- `xbox-gdk-memory.html` — **capítulo de memória do GDK console** (o "manual do devkit" público — 139KB de texto)

## 10. gcn3-instruction-set-architecture.pdf
- **URL**: https://www.amd.com/system/files/TechDocs/gcn3-instruction-set-architecture.pdf (baixado via web.archive.org — amd.com bloqueia download direto)
- **Tipo**: guia de ISA (348 páginas) — AMD GCN 3 (arquitetura do Xbox One / era GCN)
- **MD**: `md/gcn3-instruction-set-architecture.md`
- **Resumo**: ISA da linhagem GCN — o "dialeto antigo" que antecede RDNA. Serve de dicionário de hardware pra entender evolução até RDNA2: mesmos conceitos de wave, exec mask, LDS, mas com diferenças de encoding e instruções.
- **Conceitos-chave**: wave32, exec mask, LDS, VGPR, SALU, buffer ops, instruções GCN vs RDNA.

## 11. vega-7nm-shader-instruction-set-architecture.pdf
- **URL**: https://www.amd.com/system/files/TechDocs/vega-7nm-shader-instruction-set-architecture.pdf (via web.archive.org)
- **Tipo**: guia de ISA (298 páginas) — AMD Vega 7nm (fecho da era GCN)
- **MD**: `md/vega-7nm-shader-instruction-set-architecture.md`
- **Resumo**: Última iteração GCN antes do RDNA — ponte entre GCN3 e RDNA2. Útil pra ver o que mudou na transição (wave64 nativo veio no RDNA; Vega ainda era wave32 only em alguns contextos — verificar no doc).
- **Conceitos-chave**: wave32, GCN→RDNA transition, exec mask, LDS, instruções Vega.

## 12. llvm-amdgpu-usage.html → LLVM AMDGPU backend
- **URL**: https://llvm.org/docs/AMDGPUUsage.html
- **Tipo**: doc oficial LLVM
- **MD**: `md/llvm-amdgpu-usage.md` (~600KB de texto)
- **Resumo**: Como o backend AMDGPU do LLVM traduz shaders pra máquina real — modelo de memória GPU, escopos de sincronização, ABI kernel, calling convention. É onde "emular wave64" deixa de ser conceito e vira scheduling de instruções. Referência pra quem lê o código do port.
- **Conceitos-chave**: AMDGPU backend, kernel ABI, memory scopes, wave emulation, scheduling, register allocation.

## 13. wddm-architecture.html → WDDM architecture
- **URL**: https://learn.microsoft.com/en-us/windows-hardware/drivers/display/windows-vista-and-later-display-driver-model-architecture
- **Tipo**: doc Microsoft (driver model)
- **MD**: `md/wddm-architecture.md` — ⚠ página de entrada; a árvore completa de display drivers é extensa
- **Resumo**: Arquitetura WDDM: componentes user-mode/kernel-mode, Dxgkrnl, VidMm (memory manager), scheduler. O "console≠PC" documentado — explica por que o port precisa de todos os workarounds de memória.
- **Conceitos-chave**: WDDM, Dxgkrnl, VidMm, kernel-mode driver, user-mode driver (UMD), scheduling.

## 14. d3d12-programming-guide.html → guia D3D12
- **URL**: https://learn.microsoft.com/en-us/windows/win32/direct3d12/directx-12-programming-guide
- **Tipo**: doc Microsoft (índice do guia)
- **MD**: `md/d3d12-programming-guide.md` — ⚠ página índice; capítulos pesados (Resource Binding, Memory Management) são subpáginas
- **Resumo**: Guia oficial D3D12 — o que o port usa pra traduzir comandos do Xbox. Resource Binding (descriptors, heaps, root signatures) e Memory Management (residência, suballocation) são os capítulos que explicam o modelo de memória do PC.
- **Conceitos-chave**: D3D12, descriptor heaps, root signatures, resource binding, memory management, residency.

## 15. gdk-hub.html → GDK documentation hub
- **URL**: https://learn.microsoft.com/en-us/gaming/gdk/?view=gdk-2610
- **Tipo**: portal Microsoft GDK
- **MD**: `md/gdk-hub.md` — índice; capítulos de console (memory do Series X|S) são subpáginas
- **Resumo**: Hub do Game Development Kit — seção de console tem o "manual do devkit" público: como alocar os 16GB, o que é pageable, o que o título pode assumir. Essencial pra entender as garantias que o jogo original tinha.
- **Conceitos-chave**: GDK, console memory model, pageable memory, devkit assumptions, Xbox Series X|S features.

## 16. amd_zen2_hotchips2019.pdf → Zen 2 deck (HotChips 2019)
- **URL**: https://courses.grainger.illinois.edu/cs433/fa2019/projects/amd_zen_2.pdf (espelho de old.hotchips.org)
- **Tipo**: deck de slides (31 páginas) — AMD, HotChips 2019
- **MD**: `md/amd_zen2_hotchips2019.md`
- **Resumo**: Arquitetura Zen 2 — a CPU do Xbox Series X. CCX, L3, SMT, cache hierarchy. Contexto de por que a CPU do console é fixa/otimizada vs CPUs de PC variadas.
- **Conceitos-chave**: Zen 2, CCX, L3 cache, SMT, CPU architecture, HotChips 2019.

## 17. lisa_su_hotchips2019.pdf → Lisa Su keynote (HotChips 2019)
- **URL**: https://old.hotchips.org/hc31/Hot_Chips_2019_DrLisaSu_AMD_0819.pdf
- **Tipo**: keynote (43 páginas) — AMD, HotChips 2019
- **MD**: `md/lisa_su_hotchips2019.md`
- **Resumo**: Keynote da Lisa Su — contexto estratégico Zen 2 + Navi (RDNA1) que levou ao Xbox Series X. Menos técnico que os decks, mais visão de produto.
- **Conceitos-chave**: Zen 2, Navi/RDNA1, AMD strategy, console wins, HotChips 2019.

## 18. amd-rdna-whitepaper.pdf → RDNA whitepaper
- **URL**: https://www.techpowerup.com/gpu-specs/docs/amd-rdna-whitepaper.pdf (baixado via mirror geforcewww.vgamuseum.info — amd.com e techpowerup bloqueiam)
- **Tipo**: whitepaper oficial AMD (25 páginas)
- **MD**: `md/amd-rdna-whitepaper.md`
- **Resumo**: Whitepaper RDNA1 — como a AMD projetou a arquitetura que virou RDNA2 do Xbox. Cobre compute-first design, caches, SIMD, TrueAudio Next, Transmissão do pipeline gráfico. RDNA2 não tem whitepaper próprio — este + deck HotChips + ISA guide são a documentação completa.
- **Conceitos-chave**: RDNA1, compute-first, cache hierarchy, SIMD, WGP, graphics pipeline, Transmissão.

---

## Fontes listadas mas não baixadas
- ISSCC 2021 Paper 3.1 (Xbox Series X SoC power/thermal/yield) — paywalled IEEE, DOI 10.1109/ISSCC42613.2021.9366057 ⚠
- https://news.xbox.com/en-us/2020/10/28/a-closer-look-at-how-xbox-series-xs-integrates-full-amd-rdna-2-architecture
- https://docs.amd.com/v/u/en-US/rdna3-shader-instruction-set-architecture-feb-2023_0 (RDNA3 — não é o alvo; RDNA2 já está na coleção)
- https://github.com/microsoft/Xbox-GDK-Samples — samples oficiais GDK (repo; consultar online)
- https://github.com/microsoft/Xbox-ATG-Samples — coleção antiga XDK/UWP/PC (repo)
- https://github.com/microsoft/GDK — **[baixado]** → `sources/gdk-repo.html`
- https://github.com/microsoft/DirectX-Specs — **[baixado]** → `sources/directx-specs-repo.html`
