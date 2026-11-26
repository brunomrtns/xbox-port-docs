# Roteiro de leitura — ordem sugerida

1. **HotChips2020 deck** — o mapa geral: arquitetura completa do Xbox Series X. Sem ele, o resto não faz sentido.
2. **Xbox Series X A Closer Look (Xbox Wire)** — confirma os números oficiais em linguagem de produto; rápido.
3. **Feature Xbox silicon (Digital Foundry)** — interpretação jornalística do mesmo deck; preenche lacunas do PDF.
4. **AMD's RDNA 2 (Chips and Cheese)** — desce pro nível da arquitetura de shader/GPU: compute, ray tracing, LDS.
5. **rdna2-shader-instruction-set-architecture.pdf** — a referência de instruções. Consultar por demanda (291 páginas, não ler linear).
6. **TDR doc + tdr-registry-keys** — o fix do card loss já aplicado; entender o mecanismo.
7. **DirectX-Specs DRED + dred-api** — como diagnosticar "device removed" quando acontecer de novo.
8. **HAGS post** — scheduler do Windows; relevante pra latência de submit.
9. **DirectStorage portal + GDK directstorage-overview** — como o jogo stream assets no PC vs console.
10. **xbox-docs-portal + GDK repo + DirectX-Specs repo + WorkGraphs** — fontes primárias pra consultas futuras.

## Lote 2 (ISA lineage + Windows stack + repos)

11. **amd-rdna-whitepaper** — contexto do design RDNA que virou RDNA2; não é o ISA em si, é a filosofia.
12. **lisa_su_hotchips2019** — keynote: por que a MS escolheu Zen2+RDNA pro console.
13. **amd_zen2_hotchips2019** — CPU do console em detalhe (CCX, L3, SMT).
14. **gcn3-instruction-set-architecture** — ISA GCN (Xbox One). dicionário de hardware; contrastar com RDNA2 pra ver o que mudou.
15. **vega-7nm-shader-instruction-set-architecture** — último GCN; ponte pra RDNA.
16. **llvm-amdgpu-usage** — como shader vira máquina; onde "wave64→wave32" vira scheduling. Denso — consultar por seção.
17. **wddm-architecture** — console≠PC no nível do driver Windows (Dxgkrnl, VidMm).
18. **d3d12-programming-guide** — o que o port usa pra traduzir comandos; Resource Binding e Memory Management são os capítulos-chave (subpáginas).
19. **gdk-hub** — "manual do devkit" público; seção console/memory do Series X|S.
