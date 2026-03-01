import 'package:flutter/material.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.black,
      body: CustomScrollView(
        slivers: [
          _buildHero(),
          _buildServiceSection(
            title: 'Web & Apps Development',
            icon: Icons.code,
            color: const Color(0xFF00FF41),
            items: ['Custom Web Apps', 'Mobile & Desktop', 'Automation & AI'],
          ),
          _buildServiceSection(
            title: 'Hacking & Pentesting',
            icon: Icons.security,
            color: Colors.red,
            items: ['Vulnerability Assessment', 'Penetration Testing', 'Security Hardening'],
          ),
          _buildServiceSection(
            title: 'Hosting Services',
            icon: Icons.cloud_queue,
            color: Colors.deepPurpleAccent, // Orange-Purple handled in gradient
            isGradient: true,
            items: ['Managed Hosting', 'Cloud Deployment', 'DevOps & CI/CD'],
          ),
          _buildFooter(),
        ],
      ),
    );
  }

  Widget _buildHero() {
    return SliverToBoxAdapter(
      child: Container(
        height: 400,
        alignment: Alignment.center,
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Text(
              'M6r Development',
              style: TextStyle(
                fontSize: 48,
                fontWeight: FontWeight.bold,
                color: const Color(0xFF00FF41),
                fontFamily: 'JetBrains Mono',
                shadows: [
                  Shadow(blurRadius: 20, color: const Color(0xFF00FF41).withOpacity(0.5)),
                ],
              ),
            ),
            const SizedBox(height: 10),
            const Text(
              'Software Production',
              style: TextStyle(
                fontSize: 20,
                color: Colors.white70,
                letterSpacing: 2,
              ),
            ),
            const SizedBox(height: 30),
            Container(height: 2, width: 100, color: const Color(0xFF00FF41)),
          ],
        ),
      ),
    );
  }

  Widget _buildServiceSection({
    required String title,
    required IconData icon,
    required Color color,
    required List<String> items,
    bool isGradient = false,
  }) {
    return SliverToBoxAdapter(
      child: Padding(
        padding: const EdgeInsets.symmetric(vertical: 40.0, horizontal: 20.0),
        child: Column(
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(icon, color: color, size: 32),
                const SizedBox(width: 15),
                Text(
                  title,
                  style: TextStyle(
                    fontSize: 28,
                    fontWeight: FontWeight.bold,
                    color: color,
                  ),
                ),
              ],
            ),
            const SizedBox(height: 30),
            Wrap(
              spacing: 20,
              runSpacing: 20,
              alignment: WrapAlignment.center,
              children: items.map((item) => _buildServiceCard(item, color, isGradient)).toList(),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildServiceCard(String title, Color color, bool isGradient) {
    return Container(
      width: 300,
      padding: const EdgeInsets.all(24),
      decoration: BoxDecoration(
        color: const Color(0xFF050505),
        borderRadius: BorderRadius.circular(8),
        border: Border.all(color: color.withOpacity(0.1)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            title,
            style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: Colors.white),
          ),
          const SizedBox(height: 10),
          const Text(
            'High-performance solutions tailored to your workflow.',
            style: TextStyle(color: Colors.white54, fontSize: 14),
          ),
        ],
      ),
    );
  }

  Widget _buildFooter() {
    return SliverToBoxAdapter(
      child: Container(
        padding: const EdgeInsets.all(40),
        color: const Color(0xFF050505),
        child: const Column(
          children: [
            Text('M6r Development', style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
            Text('Software Production', style: TextStyle(color: Colors.white54)),
            SizedBox(height: 20),
            Text('© 2025 All Rights Reserved', style: TextStyle(color: Colors.white24, fontSize: 12)),
          ],
        ),
      ),
    );
  }
}
