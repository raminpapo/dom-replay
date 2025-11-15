# DOM Replay - Comprehensive Documentation Book

*Generated: 2025-11-15*

---

# Table of Contents

1. [Introduction](#introduction)
2. [Project Overview](#project-overview)
3. [Architecture](#architecture)
4. [Root Files](#root-files)
5. [Frontend Application](#frontend-application)
6. [WebSocket Server](#websocket-server)
7. [Helper Scripts](#helper-scripts)
8. [Appendix](#appendix)

---

# Introduction

This comprehensive book provides complete documentation for the DOM Replay project, a depth-of-market visualization tool for financial instruments. The project combines a Next.js React frontend with a Rust WebSocket backend to provide real-time market data replay functionality.

**Project Components:**

- **Frontend**: Next.js 14+ with React, TypeScript, TailwindCSS
- **Backend**: Rust WebSocket server using tokio and actix-web
- **Infrastructure**: AWS deployment via SST (Serverless Stack)
- **Data Source**: Databento market data API

---

# Project Overview


## From README Documentation

# README.md - Documentation

## File Metadata

**File Path:** `./README.md`
**File Name:** README.md
**File Size:** 5,689 bytes
**Lines:** 174
**Extension:** .md
**SHA256:** `d62f0b592292cebe96d00a278fcab48693c427c5858fca8b9ce936edf5282645`

## Complete Content

```markdown
<!-- PROJECT LOGO -->

<br />
<div align="center">

<h3 align="center">DOM Replay</h3>

<p align="center">
A depth of market tool to provide a replay of buy and sell orders for a specific financial instrument at particular times.
    <br />
    <br />
    <a href="https://orderflowreplay.com/">View Demo</a>
    ·
    <a href="https://github.com/gty3/dom-replay/issues/new?labels=bug&template=bug-report---.md">Report Bug</a>
    ·
    <a href="https://github.com/gty3/dom-replay/issues/new?labels=enhancement&template=feature-request---.md">Request Feature</a>
  </p>
</div>

<!-- TABLE OF CONTENTS -->

<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#installation">Installation</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

<!-- ABOUT THE PROJECT -->

## About The Project

![Product Screenshot](https://raw.githubusercontent.com/gty3/dom-img/main/dom-wide2.png)

`<br/>`

Replay currently runs for 5 minutes then stops, select a new time to continue.

### Built With

* [![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://reactjs.org/)
* [![AWS](https://img.shields.io/badge/AWS-FF9900?style=for-the-badge&logo=amazon-aws)](https://aws.amazon.com/)
* [![Rust](https://img.shields.io/badge/Rust-DEA584?style=for-the-badge&logo=rust)](https://www.rust-lang.org/)
* [![Nextjs](https://img.shields.io/badge/next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)](https://nextjs.org/)
* [![SST](https://img.shields.io/badge/SST-4A90E2?style=for-the-badge&logo=serverless-stack)](https://sst.dev/)
* [![Databento](https://img.shields.io/badge/Databento-DEA584?style=for-the-badge&logo=custom&logoColor=white)](https://databento.com/)

<!-- GETTING STARTED -->

## Getting Started

This project is built with SST.

### Prerequisites

AWS account
Databento account

### Installation

You can

1. Get an API Key at [https://databento.com/](https://databento.com/)
2. Clone the repo

   ```sh
   git clone https://github.com/gty3/dom-replay.git
   ```
3. Install backend and frontend NPM packages

   ```sh
   pnpm install
   ```

   ```sh
   cd nextjs
   pnpm install
   ```
4. Rename `env.example` to `.env` and add your DATABENTO_API_KEY
5. Run the backend locally

   ```sh
   npx sst dev
   ```
6. Run the frontend

   ```sh
   cd nextjs
   pnpm dev
   ```

<!-- USAGE EXAMPLES -->

## Usage

Select the top button to change replay instrument and start time.
Symbols are currently "continuous", the contract month with the highest volume is selected.

<!-- ROADMAP -->

## Roadmap

- [X] Move mbo and mbp10 value conversions from JS to Rust.
- [X] Add an instrument/dataset/time modal to frontend to send to websocket.
- [ ] Add GC instrument

<!-- CONTRIBUTING -->

## Contributing

Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

If you have a suggestion that would make this better, please fork the repo and create a pull request. You can also simply open an issue with the tag "enhancement".
Don't forget to give the project a star! Thanks again!

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

<!-- LICENSE -->

## License

Distributed under the MIT License. See `LICENSE.txt` for more information.

<!-- CONTACT -->

## Contact

Geoff Young - [@_gty__](https://x.com/_gty__)

Project Link: [https://github.com/gty3/dom-replay](https://github.com/gty3/dom-replay)

<!-- MARKDOWN LINKS & IMAGES -->

<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->

[contributors-shield]: https://img.shields.io/github/contributors/gty3/dom-replay.svg?style=for-the-badge
[contributors-url]: https://github.com/gty3/dom-replay/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/gty3/dom-replay.svg?style=for-the-badge
[forks-url]: https://github.com/gty3/dom-replay/network/members
[stars-shield]: https://img.shields.io/github/stars/gty3/dom-replay.svg?style=for-the-badge
[stars-url]: https://github.com/gty3/dom-replay/stargazers
[issues-shield]: https://img.shields.io/github/issues/gty3/dom-replay.svg?style=for-the-badge
[issues-url]: https://github.com/gty3/dom-replay/issues
[license-shield]: https://img.shields.io/github/license/gty3/dom-replay.svg?style=for-the-badge
[license-url]: https://github.com/gty3/dom-replay/blob/master/LICENSE.txt
[linkedin-shield]: https://img.shields.io/badge/-LinkedIn-black.svg?style=for-the-badge&logo=linkedin&colorB=555
[linkedin-url]: https://linkedin.com/in/linkedin_username
[product-screenshot]: https://github.com/gty3/dom-img/dom-wide2.png
[SST]: https://img.shields.io/badge/next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white
[SST-url]: https://sst.dev/
[React.js]: https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB
[React-url]: https://reactjs.org/

```

## Purpose

This file contributes to the overall functionality of the DOM Replay project.

## Analysis

This file contains 465 words across 174 lines.

## Related Files

Files in the same directory or that reference this file.



---

# Architecture

The DOM Replay project follows a modern full-stack architecture:

## Frontend Architecture

The Next.js application uses:
- **App Router**: File-based routing with React Server Components
- **State Management**: Reducer pattern for complex trading state
- **Styling**: TailwindCSS with shadcn/ui components
- **Real-time Data**: WebSocket connection to Rust backend

## Backend Architecture

The Rust WebSocket server:
- **Async Runtime**: Tokio for high-performance async I/O
- **WebSocket**: Actix-web WebSocket implementation
- **Data Processing**: Binary market data conversion from Databento
- **Deployment**: AWS Lambda with function URLs

---

# Root Files

## Configuration and Infrastructure


## package.json

## Purpose and Role

This configuration file defines settings and parameters for the project or specific tools.



## tsconfig.json

## Purpose and Role

This configuration file defines settings and parameters for the project or specific tools.



## sst.config.ts

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.



## websocketStack.ts

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.



## LICENSE.txt

## Purpose

This file contributes to the overall functionality of the DOM Replay project.



---

# Frontend Application

The Next.js frontend provides the user interface for market data visualization.


## State Management


### reducer.ts

See [full documentation](nextjs/app/[symbol]/reducer/reducer.ts_docs.md) for details.


### updateDepth.ts

See [full documentation](nextjs/app/[symbol]/reducer/updateDepth.ts_docs.md) for details.


### executeTrade.ts

See [full documentation](nextjs/app/[symbol]/reducer/executeTrade.ts_docs.md) for details.


## React Hooks


### useWebSocketConnection.ts

See [full documentation](nextjs/app/[symbol]/hooks/useWebSocketConnection.ts_docs.md) for details.


### useDomScroll.ts

See [full documentation](nextjs/app/[symbol]/hooks/useDomScroll.ts_docs.md) for details.


## UI Components


### domClient.tsx

See [full documentation](nextjs/app/[symbol]/domClient.tsx_docs.md) for details.


### priceRow.tsx

See [full documentation](nextjs/app/[symbol]/priceRow/priceRow.tsx_docs.md) for details.


---

# WebSocket Server

The Rust backend handles real-time market data streaming.

## Core Components


### main.rs

See [full documentation](websocket/src/main.rs_docs.md) for implementation details.


### handle_default.rs

See [full documentation](websocket/src/handle_default.rs_docs.md) for implementation details.


### get_data.rs

See [full documentation](websocket/src/handle_default/get_data.rs_docs.md) for implementation details.


### send_data.rs

See [full documentation](websocket/src/handle_default/send_data.rs_docs.md) for implementation details.


---

# Helper Scripts

Development and utility scripts for the project.


---

# Appendix

## Complete File Index

See [Documentation Index](index.md) for a complete list of all documented files.

## Keywords and Terms

See [Global Keywords](keywords.md) for an A-Z index of all terms, functions, and identifiers.

## Verification

See [Verification Report](verification_report.md) for documentation completeness and link validation.

---

**End of Comprehensive Book**

*Generated from 70 source files with 65 documentation files*
