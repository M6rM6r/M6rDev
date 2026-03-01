/**
 * M6r Mobile Core - API Client
 * High-rigor HTTP interaction layer.
 */

import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiClient {
  final String _baseUrl = 'https://m6r.dev/api/v1';
  final http.Client _client = http.Client();

  Map<String, String> get _headers => {
    'Content-Type': 'application/json',
    'X-System-Origin': 'm6r-mobile-v1',
    'Accept': 'application/json',
  };

  Future<dynamic> post(String endpoint, Map<String, dynamic> data) async {
    try {
      final response = await _client.post(
        Uri.parse('$_baseUrl$endpoint'),
        headers: _headers,
        body: jsonEncode(data),
      );
      return _processResponse(response);
    } catch (e) {
      throw SystemException('Network Failure: $e');
    }
  }

  Future<dynamic> get(String endpoint) async {
    try {
      final response = await _client.get(
        Uri.parse('$_baseUrl$endpoint'),
        headers: _headers,
      );
      return _processResponse(response);
    } catch (e) {
      throw SystemException('Network Failure: $e');
    }
  }

  dynamic _processResponse(http.Response res) {
    if (res.statusCode >= 200 && res.statusCode < 300) {
      return jsonDecode(res.body);
    }
    throw SystemException('API Server Error [${res.statusCode}]: ${res.body}');
  }

  void dispose() {
    _client.close();
  }
}

class SystemException implements Exception {
  final String message;
  SystemException(this.message);
  @override
  String toString() => '[ M6R ERROR ] $message';
}
