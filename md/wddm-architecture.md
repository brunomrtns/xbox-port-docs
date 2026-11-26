# WDDM Architecture - Windows drivers | Microsoft Learn

*fonte: wddm-architecture.html — convertido de HTML (nav/scripts removidos)*

Skip to main content Skip to Ask Learn chat experience 

This browser is no longer supported. 
Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. 
Download Microsoft Edge More info about Internet Explorer and Microsoft Edge 

Table of contents Exit editor mode 

Ask Learn Ask Learn 
Reading mode Table of contents Read in English Add Add to Plans Edit Copy Markdown Print 

Note 
Access to this page requires authorization. You can try signing in or changing directories . 
Access to this page requires authorization. You can try changing directories . 

# WDDM architecture 

Feedback 

Summarize this article for me 

## In this article 

The Windows Display Driver Model (WDDM) has user-mode and kernel-mode components. The following figure shows the various components of the WDDM architecture. 

The figure shows system-supplied modules as white boxes. Gray boxes represent modules that partners can provide. Applications can be system-supplied or developed by partners. 

## System-supplied modules 
The following system-supplied modules are part of the WDDM architecture: 

The Direct3D runtime is a user-mode component that provides an application API for applications. It provides various services and manages the interaction between an application, the user-mode graphics driver (UMD), and gdi32.dll . 

gdi32.dll is a user-mode library that a D3D runtime or a partner graphics client links against. A runtime or client calls a gdi32 "thunk" that routes the call to the appropriate kernel-mode function in the DirectX kernel subsystem ( Dxgkrnl ). 

Dxgkrnl is the core component of the Windows operating system's kernel-mode graphics subsystem. It facilitates communication between the operating system, the UMD, and the kernel-mode display miniport driver (KMD). Dxgkrnl includes subcomponents such as the display port driver, the memory manager ( VidMm ), and the scheduler ( VidSch ). Dxgkrnl consists of the following system files: 
dxgmms2.sys , which implements the GPU/NPU scheduler and video memory manager for WDDM versions 2.0 and later. 
dxgmms1.sys , which implements the GPU/NPU scheduler and video memory manager for WDDM versions before 2.0. 
dxgkrnl.sys , which handles everything else in the DirectX kernel subsystem, including loading the needed dxgmms.sys file, initial processing of D3DKMT Xxx calls from user mode, display modes, GPU virtualization, power management, interface with the kernel executive, and so forth. 

Win32 GDI and Win32k.sys are legacy components that some applications still use. 

## Third party-supplied modules 

The UMD is a dynamic-link library (DLL) that the Direct3D runtime loads. 

The KMD communicates with Dxgkrnl and the graphics hardware. 
A graphics hardware vendor must supply both a UMD and KMD. 
A third-party partner graphics client is a user-mode component that has its own API and framework. It calls gdi32 thunks to communicate with the kernel-mode graphics subsystem. The clients that Microsoft is aware of are listed in D3DKMT_CLIENTHINT . 

## Feedback 

Was this page helpful? 
Yes No No 

Need help with this topic? 
Want to try using Ask Learn to clarify or guide you through this topic? 

Ask Learn Ask Learn Suggest a fix? 

## Additional resources 

Last updated on 2025-11-07 

### In this article 

Was this page helpful? 

Need help with this topic? 
Want to try using Ask Learn to clarify or guide you through this topic? 

Ask Learn Ask Learn Suggest a fix? 

en-us 
Your Privacy Choices 

Theme 

Light 
Dark 
High contrast 

AI Disclaimer 
Previous Versions 
Blog 
Contribute 
Privacy 
Consumer Health Privacy 
Terms of Use 
Trademarks 
© Microsoft 2026
