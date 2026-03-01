# M6r Development - Professional Software Production

## Architecture Matrix
- **Primary Domain:** [www.m6r.dev](https://www.m6r.dev)
- **Legacy Domain:** [www.m6r.site](https://www.m6r.site)
- **Engine:** Flutter Web (Multi-Theme Segmented Architecture)
- **Infrastructure:** Firebase Global Edge Hosting

## Core Services
1.  **Web & Apps Development** (Green Theme) - High-performance digital products.
2.  **Hacking & Pentesting** (Red Theme) - Specialized security and vulnerability assessments.
3.  **Hosting Services** (Orange-Purple Theme) - Scalable, secure cloud infrastructure.

## Technical Specifications
- **Build Path:** `flutter_app/build/web`
- **Deployment Interface:** Firebase Hosting
- **Management:** `Makefile` standardized CLI

## Deployment Protocol
1. `cd flutter_app`
2. `flutter build web --release`
3. `cd ..`
4. `firebase deploy`
