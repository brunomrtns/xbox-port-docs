# Glossário — termos → definição → onde aparece

| Termo | Definição curta | Onde aparece |
|---|---|---|
| **wave32 / wave64** | Largura do grupo de threads executado junto na GPU. RDNA2 faz ambos; NVIDIA só wave32 — o port emula wave64 em cima de wave32 | ISA RDNA2 (todo o doc), Chips&Cheese, HotChips |
| **exec mask** | Bitmask por lane dizendo quais threads da wave estão ativas numa instrução | ISA RDNA2, instruções de fluxo |
| **LDS** | Local Data Share — memória compartilhada rápida dentro do compute unit | ISA RDNA2, Chips&Cheese |
| **VGPR** | Vector General Purpose Register — registradores por-lane dos shaders | ISA RDNA2 |
| **memória unificada** | CPU e GPU compartilham a mesma DRAM física (Xbox: 16GB GDDR6) | HotChips p.~10-15, Xbox Wire, DF |
| **Velocity Architecture** | Stack de storage do Xbox Series X: SSD proprietário + decompress HW + DirectStorage + Sampler Feedback Streaming | HotChips, Xbox Wire, DF |
| **DirectStorage** | API Windows pra NVMe a vários GB/s com CPU overhead mínimo — sucessora do Velocity no PC | dddd.md (portal), GDK docs, sources/directstorage-gdk.html |
| **Sampler Feedback Streaming** | HW do Xbox que carrega só os mipmaps de textura que a GPU realmente amostra | HotChips, Xbox Wire |
| **TDR** | Timeout Detection & Recovery — Windows reseta o driver GPU se um comando passa de TdrDelay (default 2s) | TDR doc (md/httpslearn...), tdr-registry-keys (sources/), INDEX §9 |
| **TdrDelay** | Chave de registry: segundos que GPU pode demorar antes do TDR disparar. Fix do card loss: =60 | TDR doc, sources/tdr-registry-keys.html |
| **DRED** | Device Removed Extended Data — dados de debug que o D3D12 gera quando o device morre (breadcrumbs, page faults) | DirectX-Specs.md, sources/dred-api.html, sources/directx-specs-repo.html |
| **HAGS** | Hardware-Accelerated GPU Scheduling — scheduler do WDDM onde a GPU agenda trabalho sozinha | Sem título.md (HAGS post) |
| **WDDM** | Windows Display Driver Model — modelo de driver gráfico do Windows (scheduler, TDR, memory manager) | TDR doc, HAGS post |
| **ReBAR** | Resizable BAR — expõe VRAM inteira pro CPU via PCIe (equivalente PC ao acesso unificado) | docs Microsoft (gta6-port-docs/), NVIDIA blog |
| **GDDR6** | Tipo de DRAM do Xbox Series X: 16GB, 10GB @560GB/s + 6GB @336GB/s | HotChips, Xbox Wire, DF |
| **Zen2** | CPU AMD do Xbox Series X: 8 cores @3.8GHz (3.6 c/ SMT), 2 CCX de 4MB L3 | HotChips, DF, Chips&Cheese |
| **RDNA2** | GPU AMD do Xbox: 52 CUs @1.825GHz, 12 TFLOPS, ray tracing HW | HotChips, ISA doc, Chips&Cheese |
| **12 TFLOPS** | Pico de compute FP32 da GPU do Xbox Series X | Todos os docs de console |
| **Quick Resume** | Feature do Xbox de suspender/resumir jogos instantaneamente | Xbox Wire |
| **mesh shading** | Pipeline D3D12 Ultimate: mesh shaders substituem vertex+geometry | HotChips, ISA RDNA2 |
| **DXR** | DirectX Raytracing — mas o GTA VI usa traversal em compute shader custom, não DXR | contexto do port |
| **PCIe** | Barramento CPU↔GPU no PC (~25GB/s gen4) — gargalo do copy-back vs 560GB/s unificado | contexto do port |
| **GDK** | Game Development Kit — SDK oficial Xbox/PC da Microsoft | sources/gdk-repo.html, sources/xbox-docs-portal.html |
| **SALU** | Shader Array Logic Unit — unidade escalar (não-vetor) do RDNA2 | ISA RDNA2 |
| **buffer/texture UAV** | Unordered Access View — recurso GPU gravável por shader (o que o port copia de volta) | contexto do port |
| **GCN** | Graphics Core Next — arquitetura GPU AMD anterior ao RDNA (Xbox One, Polaris, Vega) | gcn3-ISA, vega-ISA, rdna1-whitepaper |
| **Vega** | Última microarquitetura GCN da AMD (7nm) — ponte GCN→RDNA | vega-7nm-ISA |
| **RDNA1 / Navi** | Primeira arquitetura RDNA (25p whitepaper) — base do que virou RDNA2 no Xbox | amd-rdna-whitepaper, lisa_su_hotchips |
| **WGP** | Workgroup Processor — par de CUs que compartilham recursos no RDNA | amd-rdna-whitepaper |
| **Zen 2** | CPU AMD do Xbox Series X — CCX, L3, SMT | amd_zen2_hotchips2019, lisa_su_hotchips |
| **LLVM AMDGPU backend** | Backend do compilador LLVM que gera código de máquina AMDGPU — onde wave64→wave32 vira scheduling real | llvm-amdgpu-usage |
| **Dxgkrnl** | Kernel-mode display driver do Windows (WDDM) | wddm-architecture |
| **VidMm** | Video Memory Manager — gerenciador de memória de vídeo do WDDM | wddm-architecture |
| **UMD** | User-Mode Driver — parte do driver que roda em user-mode no WDDM | wddm-architecture |
| **KMD** | Kernel-Mode Driver — parte do driver no kernel (Dxgkrnl chama ele) | wddm-architecture |
| **GDK** | Game Development Kit — SDK Xbox/PC da Microsoft (hub + samples) | gdk-hub, sources/gdk-repo |
| **pageable memory** | Memória que pode ser paginada pro disco — o que o console permite ao título | gdk-hub (subpáginas) |
| **root signature** | Objeto D3D12 que define como shaders acessam recursos | d3d12-programming-guide |
| **descriptor heap** | Pool de descriptors D3D12 (SRV/UAV/CBV) | d3d12-programming-guide |
