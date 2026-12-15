<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/hero.svg"><img src="assets/hero.svg" width="100%" alt="Sharn Simon, Cloud and DevOps Engineer, London. A request passes a load balancer and an API, times out at Bedrock with a 504, gets fixed, and returns 200."></picture>

<p align="center">
  <a href="https://www.linkedin.com/in/sharn-simon-21b954208/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/btn-linkedin.svg"><img src="assets/btn-linkedin.svg" width="200" alt="LinkedIn"></picture></a>
  &nbsp;
  <a href="mailto:sharnjackson2002@gmail.com"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/btn-email.svg"><img src="assets/btn-email.svg" width="200" alt="Email me"></picture></a>
</p>

I'm the engineer who starts in one lane and ends up tracing why deployments fail, why queries crawl and why the cloud bill keeps climbing. Different layer, same instinct: go to where it actually breaks and make sure it can't surprise anyone twice.

**Open to Cloud, DevOps, Platform and SRE roles in the UK. Available immediately.**

<table>
  <tr><td><b>Now</b></td><td>Cloud &amp; DevOps Engineer, OG Careers, London<br>Research Volunteer, Backend &amp; Platform Engineer, ICRM, London</td></tr>
  <tr><td><b>Before</b></td><td>Centizen, India, 2023 to 2025: Software Developer, promoted to DevOps Engineer</td></tr>
  <tr><td><b>Studied</b></td><td>MSc Cyber Security (Distinction), De Montfort University<br>BEng (Hons) Computer Science &amp; Engineering, St. Xavier's Catholic College</td></tr>
  <tr><td><b>Learning</b></td><td>CKA, in progress. Rust, because the systems world is heading there.</td></tr>
  <tr><td><b>Method</b></td><td>Trace the pipeline to where it breaks. Bug or design? Build a POC. Prove the fix.</td></tr>
</table>

## Top achievements

<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/podium.svg"><img src="assets/podium.svg" width="100%" alt="Podium. First: 504 to 200, AI timeouts traced and fixed. Second: 400+ patients, a live platform at three clinical camps. Third: AWS security, a whole architecture self-built."></picture>

1. **Fixed an AI product that kept timing out.** I followed one request from the load balancer through the API to Amazon Bedrock and found two causes: misaligned timeouts, and AI responses failing validation. I fixed both, then added health checks, request tracing and synthetic tests. *OG Careers*
2. **Put a clinical platform into real use.** It has supported three clinical camps, with 400+ patients assessed by 60 clinicians. I own the infrastructure, database, backend and deployment. *ICRM*
3. **Designed and built a company's whole AWS security architecture.** Multi-account, keyless deploys, org-wide audit logging and threat detection, with CIS benchmarks checked across every account. *OG Careers*
4. **Lifted malware recall from 47.8% to 83.6%** by pairing a static-analysis AI agent with one that detonates the sample in a sandbox, then checking both with rule-based code. Tested on 100 real samples. *VERDICT, MSc dissertation*
5. **Cut the AWS bill 35%** by mapping every app's architecture, then removing and consolidating what nobody needed. *Centizen*
6. **Cut manual deployment effort 80%.** Connecting a store's custom domain took 2 to 3 hours by hand. I turned it into a self-service flow, used for 350 stores. *Centizen*
7. **Dropped mail latency 40%** by splitting the mail service out of a monolith, across 200+ tenants and 100k+ customers. *Centizen*
8. **Made PostgreSQL queries 45% faster** with indexing, raw SQL and stored procedures. *Centizen*

<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/results.svg"><img src="assets/results.svg" width="100%" alt="AWS bill down 35 percent. Manual deployment effort down 80 percent. Mail service latency down 40 percent. Malware recall up from 47.8 to 83.6 percent."></picture>

## Projects

<table>
  <tr>
    <td width="50%" valign="top"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/verdict.svg"><img src="assets/verdict.svg" width="100%" alt="A malware specimen being scanned inside a sandbox"></picture><br><br><b>VERDICT</b><br>Two AI agents investigate malware in a sandbox I built, and a non-AI layer checks their claims.<br><br><sub>Python, Anthropic API, MCP, Ghidra, CAPEv2, KVM/QEMU</sub></td>
    <td width="50%" valign="top"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/gke-devsecops.svg"><img src="assets/gke-devsecops.svg" width="100%" alt="A build passing through three security gates"></picture><br><br><b><a href="https://github.com/sharnsimon-devops/GCP-DevSecOps-Pipeline">GKE DevSecOps</a></b><br>A delivery pipeline where every build is scanned and signed off before it runs.<br><br><sub>Terraform, Jenkins, GitHub Actions, Checkov, Trivy, Helm, Istio, Binary Authorization</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/paycore.svg"><img src="assets/paycore.svg" width="100%" alt="Payments dropping into a walled vault"></picture><br><br><b><a href="https://github.com/sharnsimon-devops/PayCore">PayCore</a></b><br>Portfolio build of PCI-DSS-grade payment infrastructure on AWS.<br><br><sub>Terraform, EKS, WAF, KMS, CloudTrail</sub></td>
    <td width="50%" valign="top"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/resume-builder.svg"><img src="assets/resume-builder.svg" width="100%" alt="A tailored CV printing out"></picture><br><br><b><a href="https://resume.theogkindom.org">AI Resume Builder</a></b><br>Live app. One agent tailors the CV, a second checks its work.<br><br><sub>MCP server on AWS Bedrock</sub></td>
  </tr>
</table>

## The stack

<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/stack.svg"><img src="assets/stack.svg" width="100%" alt="Cloud: AWS, Azure, GCP. Platform: Kubernetes, Docker, Terraform, Helm. Delivery: GitHub Actions, Jenkins, Argo CD, Grafana. Data: PostgreSQL, Aurora, DynamoDB. Code: Python, Node.js, SQL, Bash, PowerShell."></picture>

## Commits and contributions

<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/commits.svg"><img src="assets/commits.svg" width="100%" alt="Commits per month over the last year, updated nightly"></picture>
<br><br>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/contributions.svg"><img src="assets/contributions.svg" width="100%" alt="A year of contributions, one tower per active day, updated nightly"></picture>

## Everything so far, as a city

<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/city.svg"><img src="assets/city.svg" width="100%" alt="A 3D city: BEng, Centizen, MSc, ICRM and OG Careers along the main street, with VERDICT, GKE DevSecOps, PayCore and AI Resume Builder in front."></picture>
