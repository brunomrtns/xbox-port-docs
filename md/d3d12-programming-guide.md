# Direct3D 12 programming guide - Win32 apps | Microsoft Learn

*fonte: d3d12-programming-guide.html — convertido de HTML (nav/scripts removidos)*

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

# Direct3D 12 programming guide 

Feedback 

Summarize this article for me 

## In this article 

Direct3D 12 provides an API and platform that allows apps to take advantage of the graphics and computing capabilities of PCs equipped with one or more Direct3D 12-compatible GPUs. 

## In this section 
Topic Description 
What is Direct3D 12? DirectX 12 introduces the next version of Direct3D, the 3D graphics API at the heart of DirectX. This version of Direct3D is faster and more efficient than any previous version. Direct3D 12 enables richer scenes, more objects, more complex effects, and full utilization of modern GPU hardware. 
What's new in Direct3D 12 Describes the most significant new documentation available with the latest SDK release. 
Understanding Direct3D 12 To write 3D games and apps for Windows 10 and Windows 10 Mobile, you must understand the basics of the Direct3D 12 technology, and how to prepare to use it in your games and apps. 
Work submission in Direct3D 12 To improve the CPU efficiency of Direct3D apps, Direct3D 12 no longer supports an immediate context associated with a device. Instead, apps record and then submit command lists , which contain drawing and resource management calls. These command lists can be submitted from multiple threads to one or more command queues, which manage the execution of the commands. This fundamental change increases single-threaded efficiency by allowing apps to pre-compute rendering work for later re-use, and it takes advantage of multi-core systems by spreading rendering work across multiple threads. 
Resource binding in Direct3D 12 Binding is the process of linking resource objects to the shaders of the graphics pipeline. 
Memory management in Direct3D 12 Moving to D3D12 involves doing proper synchronization and management of memory residency. Managing memory residency means even more synchronization must be done. This section covers memory management strategies, and suballocation within heaps and buffers. 
Multi-adapter systems Describes support in Direct3D 12 for systems that have multiple adapters installed, covering scenarios where your application explicitly targets multiple GPU adapters, and scenarios where drivers implicitly use multiple GPU adapters on behalf of your application. 
Multi-engine synchronization This topic discusses synchronizing access to the multiple independent engines found in most modern GPUs. 
Rendering This section contains information about rendering features new to Direct3D 12 (and Direct3D 11.3). 
Advanced Shader Delivery Advanced Shader Delivery precompiles Direct3D 12 shaders in the cloud and delivers them at download time, reducing first-launch load times, in-game shader compilation stutter, and power consumption. 
Counters, queries and performance measurement The following sections describe features for use in performance testing and improvement, such as queries, counters, timing, and predication. 
Working with Direct3D 11, Direct3D 10 and Direct2D This section covers interop techniques with earlier versions of Direct3D and Direct2D, the Direct3D 11on12 API, and porting guidelines from Direct3D 11 to Direct3D 12. 
Working samples Working samples are available for download, showing the usage of a number of features of Direct3D 12. 
D3D12 code walk-throughs This section provides code for sample scenarios. Many of the walk-throughs provide details on what coding is required to be added to a basic sample, to avoid repeating the basic component code for each scenario. 
Debugging and diagnostics with Direct3D 12 Includes topics that describes how to make best use of the Direct3D 12 Debug Layer with GPU-based validation (GBV), and how to use Device Removed Extended Data (DRED). 

## Related topics 
Direct3D 12 Graphics 
Direct3D 12 Reference 
DirectX advanced learning video tutorials 

## Feedback 

Was this page helpful? 
Yes No No 

Need help with this topic? 
Want to try using Ask Learn to clarify or guide you through this topic? 

Ask Learn Ask Learn Suggest a fix? 

## Additional resources 

Last updated on 2026-09-10 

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
