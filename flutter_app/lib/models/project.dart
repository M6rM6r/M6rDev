/**
 * M6r Mobile Core - Project Model
 * Linear, validated data structure.
 */

class Project {
  final int id;
  final String title;
  final String description;
  final String category;
  final String image;
  final List<String> tags;

  Project({
    required this.id,
    required this.title,
    required this.description,
    required this.category,
    required this.image,
    required this.tags,
  });

  factory Project.fromJson(Map<String, dynamic> json) {
    return Project(
      id: json['id'] as int,
      title: json['title'] as String,
      description: json['description'] as String,
      category: json['category'] as String,
      image: json['image'] as String,
      tags: List<String>.from(json['tags'] ?? []),
    );
  }

  Map<String, dynamic> toJson() => {
    'id': id,
    'title': title,
    'description': description,
    'category': category,
    'image': image,
    'tags': tags,
  };
}
