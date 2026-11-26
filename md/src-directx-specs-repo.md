# GitHub - microsoft/DirectX-Specs: Engineering specs for DirectX features. · GitHub

*fonte: sources/directx-specs-repo.html — HTML→markdown (nav/scripts removidos)*

Skip to content 

## Navigation Menu 

Sign in 

Products 

Platform 
GitHub Repository hosting, code review, and collaboration 
Copilot AI coding agent for tasks, projects, and automated work 

Build & Ship 
Actions CI/CD and automation 
Code Quality Quality analysis, fixes, and enforcement 
Codespaces Cloud development environments 

Secure 
Code Security Vulnerability detection and remediation 
Secret Protection Secret scanning and leak prevention 
All Features 

Developers 

Learn 
Documentation 
Training 
Certifications 

Build 
Build with Copilot 
Customize Copilot 
Integrations 

Explore 
Trending repos 
GitHub Sponsors 
Developer articles 

Changelog 
Changelog Your source for the latest features, improvements, and fixes across GitHub products, all in one place. 

Businesses 

By Stage 
Enterprises 
Team 
Startups 
Nonprofits 

By Industry 
Healthcare 
Financial services 
Manufacturing 
Government 
See all industries 

Evaluate GitHub 
Why GitHub 
Customer Stories 
Business insights 
Trust Center 

Add-ons 
GitHub Advanced Security Enterprise-grade code security 
Copilot for business Enterprise-grade AI features 
Premium Support Enterprise-grade 24/7 support 

Resources 

Learn & Connect 
Documentation 
Resource center 
Blog 
Events & webinars 
Community Forum 
Customer Stories 
Integrations 

Support 
Customer support 
Training 
GitHub Status 

Company 
About 
Partners 
Changelog 

GitHub Universe 
GitHub Universe The event for developers, by developers — talks, workshops, and what’s next for GitHub. 
Pricing 

Search / 

Sign in Sign up 
Appearance settings 

You signed in with another tab or window. Reload to refresh your session. You signed out in another tab or window. Reload to refresh your session. You switched accounts on another tab or window. Reload to refresh your session. Dismiss alert 

{{ message }} 

microsoft 
DirectX-Specs 

## Repository navigation 

Code 
Issues 40 ( 40 ) 
Pull requests 12 ( 12 ) 
Actions 
Projects 
Security and quality 
Insights 

More items 

DirectX-Specs Public 

Notifications You must be signed in to change notification settings 
Fork 188 ( 188 ) 
Star 859 ( 859 ) You must be signed in to star a repository 

## About 
Engineering specs for DirectX features. 
devblogs.microsoft.com/directx/ 

### Resources 
Readme 
CC-BY-4.0, MIT licenses found 

### Code of conduct 
Code of conduct 

### Security policy 
Security policy 

Activity 
Custom properties 

### Stars 
859 stars 

### Watchers 
63 watching 

### Forks 
188 forks 
Report repository 

master 

Branches Tags 

Go to file Code 
Open more actions menu 

## Latest commit 

## History 588 Commits 

588 Commits 

## Folders and files 

Name Name 
Last commit message 
Last commit date 

DirectSR 

DirectSR 

_includes 

_includes 

d3d 

d3d 

.gitignore 

.gitignore 

LICENSE 

LICENSE 

LICENSE-CODE 

LICENSE-CODE 

README.md 

README.md 

SECURITY.md 

SECURITY.md 

es-metadata.yml 

es-metadata.yml 

View all files 

## Repository files navigation 

README 
Code of conduct 
CC-BY-4.0 license 
MIT license 
Security 

More items 

This repository publishes the engineering specs for a number of DirectX features.
It supplements the official API documentation with an extra level of detail that can be useful to expert developers. 
Note that some of this material (especially in older specs) may not have been kept up to
date with changes that occurred since the spec was written. 
These specs are presented with different interfaces at two different URLs: 
To read the specs, use https://microsoft.github.io/DirectX-Specs 
To view history, clone, file an issue or prepare a pull request, use https://github.com/Microsoft/DirectX-Specs 
Make sure that you visit the DirectX Landing Page for more resources for DirectX developers. 

## Direct3D 12 

Rendering Pipeline 
Conservative Rasterization 
Depth Bounds Test 
Enhanced Barriers 
Feature Level 12_2 
Increased Dispatch Dimension 
Mesh Shader 
Programmable Sample Positions 
Rasterizer Ordered Views 
Raytracing 
Raytracing2 
R9G9B9E5_SHAREDEXP RTV and UAV support 
Sampler Feedback 
Tiled Resources Tier 4 
UAV of Depth Buffer 
View Instancing 
Variable Rate Shading 
Work Graphs 

Structure of D3D 
Resource Binding 
Indirect Drawing 
Counters & Queries 
CPU Timeline Query Resolution 
Relaxed Format Casting Rules 
Revised View Creation APIs 
UAV Typed Load 
Planar Depth Stencil 
Vulkan Compatibility Features 
Tight Resource Alignment 
Resources and Heaps 
Periodic Trim Notifications 
API Extensions (preview) 
Advanced Shader Delivery 
Serialized Root Signatures 
Shader Cache Registration API 
Explicit PSDBs 
Shader Compilers 
State Object Database 
Device Cache Statistics 
Device-Wide Default Explicit PSDB (work in progress, not in preview yet) 
Application Identity 
Partial Graphics Programs 
Driver Compiler Flags 
State Object Compiler End-to-End Testing 

Performance 
CPU Efficiency 
Render Passes 
Background Processing 
Shader Cache 
GPU Upload Heaps 
Runtime Bypass 
Command Queue Dynamic Priority 
Guid Texture Layout 
Async Commands ( fallback ) 

Video 
Motion Estimation 
Protected Resources 
Video Protected Resource Support 
Video Encoding (multiple specs) 
Video Processing LUT (Preview) 

HLSL 
Shader Model 6.0 
Shader Model 6.1 
Shader Model 6.2 
Shader Model 6.3 
Shader Model 6.4 
Shader Model 6.5 
Shader Model 6.6 
Shader Model 6.7 
Shader Model 6.8 
Shader Model 6.9 
SV_Barycentrics 
SV_ViewID 

Developer Features 
Agility SDK 
Device Removed Extended Data 
Debug Object Auto Name 
Debug Layer Message Callbacks 
Independent Devices 
WriteBufferImmediate 
CheckFeatureSupport1 

GPU Debugging 
DirectX Dump Files 
Debug Break 
PIX Markers 
Driver Reported Messages 

Tools 
Recreate At GPUVA 
Application Specific Driver State 

Misc 
D3D12 on Windows 7 
Translation Layer Resource Interoperability (9on12 and 11on12) 

In-development specifications 
D3D APIs for Shader Model 6.10 Linear Algebra 
ExecuteTileMappings 
MLIR Programs & Compute Graphs 
Work Lists (work in progress, not in preview yet) 
D3D12_Video_Encoding_ReadableReconpic 
These D3D12 specs were written as incremental deltas, with a separate spec per feature area.
Baseline information about rendering pipeline behaviors that are common between D3D11 and D3D12
was inherited from the D3D11 spec rather than being duplicated into the 12 documentation.
We have an ambition of refactoring this material to present more of a unified how-things-are-now
view, rather than a historical what-changed-to-get-here, and to merge in foundational
information from the D3D11 spec. Contributions welcome if you'd like to help with that! 
This is not yet a complete set of D3D12 specs: we'll be adding more as time permits.
Please let us know if there are particular areas you'd like to see prioritized. 

## Direct3D 11 
Direct3D 11.3 Functional Specification 
This is a single combined spec, covering all functionality of D3D versions from 10 to 11.3. 

## Related links 
DirectX API documentation 
DirectX Developer Blog 
DirectX team on Twitter 
DirectX Discord server 
PIX on Windows 
DirectX Graphics Samples 
D3DX12 (the D3D12 Helper Library) 
D3D12 Raytracing Fallback Layer 
D3D12 Residency Starter Library 
D3D12 MultiGPU Starter Library 
DirectX Tool Kit 
D3DDred debugger extension 

# Contributing 
This project welcomes contributions and suggestions. Most contributions require you to agree to a
Contributor License Agreement (CLA) declaring that you have the right to, and actually do, grant us
the rights to use your contribution. For details, visit https://cla.microsoft.com . 
When you submit a pull request, a CLA-bot will automatically determine whether you need to provide
a CLA and decorate the PR appropriately (e.g., label, comment). Simply follow the instructions
provided by the bot. You will only need to do this once across all repos using our CLA. 
This project has adopted the Microsoft Open Source Code of Conduct .
For more information see the Code of Conduct FAQ or
contact opencode@microsoft.com with any additional questions or comments. 

# Legal Notices 
Microsoft and any contributors grant you a license to the Microsoft documentation and other content
in this repository under the Creative Commons Attribution 4.0 International Public License ,
see the LICENSE file, and grant you a license to any code in the repository under the MIT License , see the LICENSE-CODE file. 
Microsoft, Windows, Microsoft Azure and/or other Microsoft products and services referenced in the documentation
may be either trademarks or registered trademarks of Microsoft in the United States and/or other countries.
The licenses for this project do not grant you rights to use any Microsoft names, logos, or trademarks.
Microsoft's general trademark guidelines can be found at http://go.microsoft.com/fwlink/?LinkID=254653 . 
Privacy information can be found at https://privacy.microsoft.com/en-us/ 
Microsoft and any contributors reserve all other rights, whether under their respective copyrights, patents,
or trademarks, whether by implication, estoppel or otherwise. 

## About 
Engineering specs for DirectX features. 
devblogs.microsoft.com/directx/ 

### Resources 
Readme 
CC-BY-4.0, MIT licenses found 

### Code of conduct 
Code of conduct 

### Security policy 
Security policy 

Activity 
Custom properties 

### Stars 
859 stars 

### Watchers 
63 watching 

### Forks 
188 forks 
Report repository 

## Releases 

## Packages 

## Used by 

## Contributors 

## Languages 

## Footer 

© 2026 GitHub, Inc. 

### Footer navigation 
Terms 
Privacy 
Security 
Status 
Community 
Docs 
Contact 
Manage cookies 
Do not share my personal information 
You can’t perform that action at this time.
