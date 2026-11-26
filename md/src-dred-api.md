# D3D12_DEVICE_REMOVED_EXTENDED_DATA1 - Win32 apps | Microsoft Learn

*fonte: sources/dred-api.html — HTML→markdown (nav/scripts removidos)*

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

# D3D12_DEVICE_REMOVED_EXTENDED_DATA1 structure (d3d12.h) 

Feedback 

Summarize this article for me 

## In this article 

Represents Device Removed Extended Data (DRED) version 1.1 device removal data, so that debuggers and debugger extensions can access DRED data. Also see D3D12_VERSIONED_DEVICE_REMOVED_EXTENDED_DATA . 
This structure is not used by any interface methods, and it provides no runtime API access. 

## Syntax typedef struct D3D12_DEVICE_REMOVED_EXTENDED_DATA1 {
 HRESULT DeviceRemovedReason;
 D3D12_DRED_AUTO_BREADCRUMBS_OUTPUT AutoBreadcrumbsOutput;
 D3D12_DRED_PAGE_FAULT_OUTPUT PageFaultOutput;
} D3D12_DEVICE_REMOVED_EXTENDED_DATA1; 

## Members 
DeviceRemovedReason 
An HRESULT containing the reason the device was removed (matches the return value of GetDeviceRemovedReason ). Also see COM Error Codes (UI, Audio, DirectX, Codec) . 
AutoBreadcrumbsOutput 
A D3D12_DRED_AUTO_BREADCRUMBS_OUTPUT value that contains the auto-breadcrumb state prior to device removal. 
PageFaultOutput 
A D3D12_DRED_PAGE_FAULT_OUTPUT value that contains page fault data if device removal was the result of a GPU page fault. 

## Requirements 

Requirement Value 
Minimum supported client Windows 10 Build 20348 
Minimum supported server Windows 10 Build 20348 
Header d3d12.h 

## See also 
Core structures 
D3D12_VERSIONED_DEVICE_REMOVED_EXTENDED_DATA 
Use DRED to diagnose GPU faults 

## Feedback 

Was this page helpful? 
Yes No No 

Need help with this topic? 
Want to try using Ask Learn to clarify or guide you through this topic? 

Ask Learn Ask Learn Suggest a fix? 

## Additional resources 

Last updated on 2024-02-22 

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
