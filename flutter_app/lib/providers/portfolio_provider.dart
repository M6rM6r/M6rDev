import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

class PortfolioProvider with ChangeNotifier {
  bool _isConsulting = false;
  String _aiResponse = "";

  bool get isConsulting => _isConsulting;
  String get aiResponse => _aiResponse;

  // Service Configurator State
  final Map<String, bool> _selectedServices = {
    'Web': true,
    'Mobile': false,
    'Security': false,
    'Hosting': false,
    'AI': false,
  };

  Map<String, bool> get selectedServices => _selectedServices;

  void toggleService(String key) {
    _selectedServices[key] = !(_selectedServices[key] ?? false);
    notifyListeners();
  }

  double get estimatedComplexity {
    double total = 0;
    if (_selectedServices['Web']!) total += 20;
    if (_selectedServices['Mobile']!) total += 35;
    if (_selectedServices['Security']!) total += 25;
    if (_selectedServices['Hosting']!) total += 15;
    if (_selectedServices['AI']!) total += 40;
    return total;
  }

  final String _baseUrl = 'https://m6r.dev/api/v1';

  Future<void> askConsultant(String query) async {
    _isConsulting = true;
    _aiResponse = "Initializing connection to M6r Intelligence Core...";
    notifyListeners();

    try {
      final response = await http.post(
        Uri.parse('$_baseUrl/ai/consult'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'query': query, 'context': 'technical_consultation'}),
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        _aiResponse = data['response'];
      } else {
        _aiResponse = "Error: System response code ${response.statusCode}";
      }
    } catch (e) {
      _aiResponse = "Failure: Unable to reach intelligence node. Check network state.";
    } finally {
      _isConsulting = false;
      notifyListeners();
    }
  }
}
