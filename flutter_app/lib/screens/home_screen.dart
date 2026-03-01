import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/portfolio_provider.dart';
import 'dart:async';
import 'dart:math';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  String _systemMetric = "LATENCY: 24ms | CPU: 12% | THREADS: 1024";
  late Timer _timer;

  @override
  void initState() {
    super.initState();
    _startMetricSimulation();
  }

  void _startMetricSimulation() {
    _timer = Timer.periodic(const Duration(seconds: 3), (timer) {
      if (mounted) {
        setState(() {
          final rand = Random();
          _systemMetric = "LATENCY: ${rand.nextInt(40) + 10}ms | CPU: ${rand.nextInt(15) + 5}% | THREADS: ${1000 + rand.nextInt(100)}";
        });
      }
    });
  }

  @override
  void dispose() {
    _timer.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.black,
      body: Column(
        children: [
          _buildSystemVitalityTicker(),
          Expanded(
            child: CustomScrollView(
              slivers: [
                _buildHero(),
                _buildConsultantTerminal(context),
                _buildServiceConfigurator(context),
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
                  color: Colors.deepPurpleAccent,
                  isGradient: true,
                  items: ['Managed Hosting', 'Cloud Deployment', 'DevOps & CI/CD'],
                ),
                _buildTechnicalRoadmap(),
                _buildClientsSection(),
                _buildPortfolioSection(),
                _buildFooter(),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildSystemVitalityTicker() {
    return Container(
      width: double.infinity,
      color: const Color(0xFF050505),
      padding: const EdgeInsets.symmetric(vertical: 8, horizontal: 20),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Row(
            children: [
              Container(
                width: 8,
                height: 8,
                decoration: const BoxDecoration(color: Color(0xFF00FF41), shape: BoxShape.circle),
              ),
              const SizedBox(width: 10),
              const Text(
                'M6R_SYSTEM_STABLE',
                style: TextStyle(color: Color(0xFF00FF41), fontSize: 10, fontFamily: 'JetBrains Mono', fontWeight: FontWeight.bold),
              ),
            ],
          ),
          Text(
            _systemMetric,
            style: const TextStyle(color: Colors.white24, fontSize: 10, fontFamily: 'JetBrains Mono'),
          ),
        ],
      ),
    );
  }

  Widget _buildHero() {
    return SliverToBoxAdapter(
      child: Container(
        height: 400,
        alignment: Alignment.center,
        color: Colors.black,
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

  Widget _buildConsultantTerminal(BuildContext context) {
    final provider = Provider.of<PortfolioProvider>(context);
    final controller = TextEditingController();

    return SliverToBoxAdapter(
      child: Container(
        margin: const EdgeInsets.symmetric(horizontal: 20, vertical: 20),
        padding: const EdgeInsets.all(20),
        decoration: BoxDecoration(
          color: const Color(0xFF050505),
          border: Border.all(color: const Color(0xFF00FF41).withOpacity(0.2)),
          borderRadius: BorderRadius.circular(4),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Row(
              children: [
                Icon(Icons.terminal, color: Color(0xFF00FF41), size: 16),
                SizedBox(width: 10),
                Text(
                  'TECHNICAL_CONSULTANT_V1.0',
                  style: TextStyle(color: Color(0xFF00FF41), fontFamily: 'JetBrains Mono', fontSize: 12),
                ),
              ],
            ),
            const SizedBox(height: 20),
            if (provider.aiResponse.isNotEmpty)
              Container(
                margin: const EdgeInsets.only(bottom: 20),
                padding: const EdgeInsets.all(15),
                decoration: BoxDecoration(
                  color: Colors.black,
                  border: Border.all(color: Colors.white10),
                ),
                child: Text(
                  provider.aiResponse,
                  style: const TextStyle(color: Colors.white70, fontFamily: 'JetBrains Mono', fontSize: 14),
                ),
              ),
            Row(
              children: [
                const Text('>', style: TextStyle(color: Color(0xFF00FF41), fontWeight: FontWeight.bold)),
                const SizedBox(width: 10),
                Expanded(
                  child: TextField(
                    controller: controller,
                    style: const TextStyle(color: Colors.white, fontFamily: 'JetBrains Mono'),
                    decoration: const InputDecoration(
                      hintText: 'Enter technical requirement or query...',
                      hintStyle: TextStyle(color: Colors.white24),
                      border: InputBorder.none,
                    ),
                    onSubmitted: (val) {
                      if (val.isNotEmpty) provider.askConsultant(val);
                    },
                  ),
                ),
                if (provider.isConsulting)
                  const SizedBox(
                    width: 20,
                    height: 20,
                    child: CircularProgressIndicator(strokeWidth: 2, color: Color(0xFF00FF41)),
                  )
                else
                  IconButton(
                    icon: const Icon(Icons.send, color: Color(0xFF00FF41), size: 18),
                    onPressed: () {
                      if (controller.text.isNotEmpty) provider.askConsultant(controller.text);
                    },
                  ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildServiceConfigurator(BuildContext context) {
    final provider = Provider.of<PortfolioProvider>(context);
    return SliverToBoxAdapter(
      child: Container(
        padding: const EdgeInsets.all(40),
        color: Colors.black,
        child: Column(
          children: [
            const Text(
              'SERVICE_CONFIGURATOR',
              style: TextStyle(color: Colors.white, fontSize: 24, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 10),
            Text(
              'Estimated System Complexity: ${provider.estimatedComplexity.toInt()}%',
              style: const TextStyle(color: Color(0xFF00FF41), fontFamily: 'JetBrains Mono', fontSize: 12),
            ),
            const SizedBox(height: 40),
            Wrap(
              spacing: 15,
              runSpacing: 15,
              children: provider.selectedServices.keys.map((key) {
                final isSelected = provider.selectedServices[key]!;
                return FilterChip(
                  label: Text(key),
                  selected: isSelected,
                  onSelected: (_) => provider.toggleService(key),
                  backgroundColor: Colors.black,
                  selectedColor: const Color(0xFF00FF41).withOpacity(0.2),
                  checkmarkColor: const Color(0xFF00FF41),
                  labelStyle: TextStyle(
                    color: isSelected ? const Color(0xFF00FF41) : Colors.white38,
                    fontFamily: 'JetBrains Mono',
                  ),
                  shape: RoundedRectangleBorder(
                    side: BorderSide(color: isSelected ? const Color(0xFF00FF41) : Colors.white10),
                    borderRadius: BorderRadius.circular(4),
                  ),
                );
              }).toList(),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildTechnicalRoadmap() {
    return SliverToBoxAdapter(
      child: Container(
        padding: const EdgeInsets.symmetric(vertical: 80, horizontal: 20),
        color: Colors.black,
        child: Column(
          children: [
            const Text(
              'PRODUCTION_TIMELINE',
              style: TextStyle(color: Colors.white, fontSize: 24, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 60),
            Column(
              children: [
                _buildRoadmapStep('PHASE_01', 'Architectural Audit & Logic Mapping', true),
                _buildRoadmapStep('PHASE_02', 'Core Development & Integration', true),
                _buildRoadmapStep('PHASE_03', 'Security Hardening & QA', false),
                _buildRoadmapStep('PHASE_04', 'Global Deployment & Monitoring', false),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildRoadmapStep(String phase, String title, bool completed) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 30),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Text(
            phase,
            style: TextStyle(
              color: completed ? const Color(0xFF00FF41) : Colors.white10,
              fontFamily: 'JetBrains Mono',
              fontWeight: FontWeight.bold,
            ),
          ),
          const SizedBox(width: 20),
          Container(height: 1, width: 40, color: Colors.white10),
          const SizedBox(width: 20),
          Text(
            title,
            style: TextStyle(
              color: completed ? Colors.white70 : Colors.white10,
              fontSize: 16,
            ),
          ),
        ],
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
      child: Container(
        color: Colors.black,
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
                  style: TextStyle(fontSize: 28, fontWeight: FontWeight.bold, color: color),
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
        color: Colors.black,
        borderRadius: BorderRadius.circular(8),
        border: Border.all(color: color.withOpacity(0.3)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(title, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: Colors.white)),
          const SizedBox(height: 10),
          const Text(
            'High-performance solutions tailored to your workflow.',
            style: TextStyle(color: Colors.white54, fontSize: 14),
          ),
        ],
      ),
    );
  }

  Widget _buildClientsSection() {
    return SliverToBoxAdapter(
      child: Container(
        padding: const EdgeInsets.symmetric(vertical: 80, horizontal: 20),
        color: Colors.black,
        child: Column(
          children: [
            const Text(
              'TRUSTED BY ENTITIES',
              style: TextStyle(color: Colors.white38, letterSpacing: 4, fontSize: 14, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 40),
            Wrap(
              spacing: 60,
              runSpacing: 40,
              alignment: WrapAlignment.center,
              children: [
                _buildClientLogo('TECH_CORP'),
                _buildClientLogo('SAUDI_GOV_REF'),
                _buildClientLogo('ALPHA_SYSTEMS'),
                _buildClientLogo('CYBER_SHIELD'),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildClientLogo(String name) {
    return Opacity(
      opacity: 0.5,
      child: Text(
        name,
        style: const TextStyle(
          color: Colors.white,
          fontSize: 22,
          fontWeight: FontWeight.w900,
          fontFamily: 'JetBrains Mono',
        ),
      ),
    );
  }

  Widget _buildPortfolioSection() {
    return SliverToBoxAdapter(
      child: Container(
        color: Colors.black,
        padding: const EdgeInsets.symmetric(vertical: 80, horizontal: 20),
        child: Column(
          children: [
            const Text(
              'DEPLOYED SYSTEMS',
              style: TextStyle(fontSize: 32, fontWeight: FontWeight.bold, color: Colors.white),
            ),
            const SizedBox(height: 10),
            Container(height: 2, width: 60, color: const Color(0xFF00FF41)),
            const SizedBox(height: 60),
            Wrap(
              spacing: 30,
              runSpacing: 30,
              alignment: WrapAlignment.center,
              children: [
                _buildProjectCard(
                  'WAssistant.site',
                  'AI-Driven WhatsApp Automation Engine',
                  ['Python', 'OpenAI', 'Redis'],
                  const Color(0xFF00FF41),
                ),
                _buildProjectCard(
                  'Vault-Guard',
                  'Pentesting & Vulnerability Scanner',
                  ['Go', 'Kali', 'Nmap'],
                  Colors.red,
                ),
                _buildProjectCard(
                  'Cloud-Core',
                  'High-Availability Hosting Cluster',
                  ['Docker', 'Nginx', 'SSL'],
                  Colors.deepPurpleAccent,
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildProjectCard(String title, String desc, List<String> tags, Color accent) {
    return Container(
      width: 380,
      decoration: BoxDecoration(
        color: Colors.black,
        borderRadius: BorderRadius.circular(4),
        border: Border(left: BorderSide(color: accent, width: 4), bottom: BorderSide(color: Colors.white12, width: 1)),
      ),
      padding: const EdgeInsets.all(30),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(title, style: const TextStyle(fontSize: 22, fontWeight: FontWeight.bold, color: Colors.white)),
          const SizedBox(height: 15),
          Text(desc, style: const TextStyle(color: Colors.white70, fontSize: 15)),
          const SizedBox(height: 25),
          Wrap(
            spacing: 10,
            children: tags.map((tag) => Container(
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
              decoration: BoxDecoration(
                border: Border.all(color: Colors.white24),
                borderRadius: BorderRadius.circular(2),
              ),
              child: Text(tag, style: const TextStyle(color: Colors.white38, fontSize: 12, fontFamily: 'JetBrains Mono')),
            )).toList(),
          ),
        ],
      ),
    );
  }

  Widget _buildFooter() {
    return SliverToBoxAdapter(
      child: Container(
        padding: const EdgeInsets.all(60),
        color: Colors.black,
        child: const Column(
          children: [
            Text('M6r Development', style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 18)),
            SizedBox(height: 5),
            Text('Software Production', style: TextStyle(color: Colors.white54, fontSize: 14)),
            SizedBox(height: 40),
            Text('STATUS: PRODUCTION_STABLE', style: TextStyle(color: Color(0xFF00FF41), fontSize: 10, fontFamily: 'JetBrains Mono')),
            SizedBox(height: 10),
            Text('© 2025 All Rights Reserved', style: TextStyle(color: Colors.white24, fontSize: 11)),
          ],
        ),
      ),
    );
  }
}
