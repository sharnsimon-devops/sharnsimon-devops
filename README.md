<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/hero.svg"><img src="assets/hero.svg" width="100%" alt="Sharn Simon, Cloud and DevOps Engineer, London. A request passes a load balancer and an API, times out at Bedrock with a 504, gets fixed, and returns 200."></picture>

<p align="center">
  <a href="https://www.linkedin.com/in/sharn-simon-21b954208/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/btn-linkedin.svg"><img src="assets/btn-linkedin.svg" width="200" alt="LinkedIn"></picture></a>
  &nbsp;
  <a href="mailto:sharnjackson2002@gmail.com"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/btn-email.svg"><img src="assets/btn-email.svg" width="200" alt="Email me"></picture></a>
</p>

I'm the engineer who starts in one lane and ends up tracing why deployments fail, why queries crawl and why the cloud bill keeps climbing. Different layer, same instinct: go to where it actually breaks and make sure it can't surprise anyone twice.

**Open to Cloud, DevOps, Platform and SRE roles in the UK. Available immediately.**

<table>
  <tr><td><b>Now</b></td><td>Cloud &amp; DevOps Engineer at OG Careers<br>Backend &amp; Platform Engineer at ICRM (volunteer)</td></tr>
  <tr><td><b>Studied</b></td><td>MSc Cyber Security (Distinction), De Montfort University<br>BEng Computer Science &amp; Engineering</td></tr>
  <tr><td><b>Learning</b></td><td>Rust, because the systems world is heading there</td></tr>
  <tr><td><b>Method</b></td><td>Trace the pipeline to where it breaks. Bug or design? Build a POC. Prove the fix.</td></tr>
</table>

## What I've shipped

<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/results.svg"><img src="assets/results.svg" width="100%" alt="App running cost down 40 percent. PostgreSQL 45 percent faster. Mail service latency down 40 percent. Malware recall up from 47.8 to 83.6 percent."></picture>

- **Fixed intermittent 504s in an AI product.** I followed one request from the load balancer through the API to Amazon Bedrock, found two causes nobody had connected, and fixed both. That's the story playing at the top of this page.
- **Cut an app's cost 40%** by moving it off a relational database it never needed, with zero-downtime dual writes and a tested rollback.
- **Made PostgreSQL queries 45% faster** with indexing and raw SQL, and split a mail service into a microservice that dropped latency 40% across 200k+ customers.
- **Lifted malware recall from 47.8% to 83.6%** with VERDICT, an agentic AI analysis framework running on a KVM/QEMU detonation lab I built.
- **Replaced long-lived deploy keys** with GitHub Actions and OIDC, and fenced an AI service behind Bedrock Guardrails and SQS.

## Projects

<table>
  <tr>
    <td width="50%" valign="top"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/verdict.svg"><img src="assets/verdict.svg" width="100%" alt="A malware specimen being scanned inside a sandbox"></picture><br><br><b>VERDICT</b><br>Agentic AI malware analysis on a KVM/QEMU sandbox lab.<br><br><sub>Python, Anthropic API, MCP</sub></td>
    <td width="50%" valign="top"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/gke-devsecops.svg"><img src="assets/gke-devsecops.svg" width="100%" alt="A build passing through three security gates"></picture><br><br><b>GKE DevSecOps</b><br>A delivery pipeline where every build is scanned and signed off before it runs.<br><br><sub>Terraform, Jenkins, GitHub Actions, Checkov, Trivy, Helm, Istio, Binary Authorization</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/paycore.svg"><img src="assets/paycore.svg" width="100%" alt="Payments dropping into a walled vault"></picture><br><br><b>PayCore</b><br>PCI-grade payment infrastructure on AWS.<br><br><sub>Terraform, EKS, WAF, KMS, CloudTrail</sub></td>
    <td width="50%" valign="top"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/resume-builder.svg"><img src="assets/resume-builder.svg" width="100%" alt="A tailored CV printing out"></picture><br><br><b>AI Resume Builder</b><br>Live app that tailors CVs to the job.<br><br><sub>MCP server on AWS Bedrock</sub></td>
  </tr>
</table>

## The stack

<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/stack.svg"><img src="assets/stack.svg" width="100%" alt="Cloud: AWS, Azure, GCP. Platform: Kubernetes, Docker, Terraform, Helm. Delivery: GitHub Actions, Jenkins, Grafana. Data: PostgreSQL, DynamoDB. Code: Python, Node.js, Bash, Rust (learning)."></picture>

## A year of contributions, as a city

<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/city.svg"><img src="assets/city.svg" width="100%" alt="The last year of GitHub contributions drawn as a 3D city"></picture>

<sub>One tower per active day, redrawn every night by <a href=".github/workflows/city.yml">a GitHub Action</a>. The 3D is <a href="scripts/voxel.py">a small Python engine</a> that bakes every camera angle into SVG, because READMEs can't run JavaScript.</sub>
