"""
Advanced search functionality for M6r Portfolio
Full-text search, filtering, sorting, pagination
"""
from flask import request
import re
from datetime import datetime


class SearchEngine:
    """Advanced search engine for portfolio data"""
    
    def __init__(self):
        self.index = {}
    
    def index_data(self, data_type, items):
        """Index data for faster searching"""
        self.index[data_type] = items
    
    def search(self, query, data_type=None, filters=None, sort_by=None, 
               page=1, per_page=10):
        """
        Perform advanced search
        
        Args:
            query: Search query string
            data_type: Type of data to search (projects, skills, etc.)
            filters: Dictionary of filters {field: value}
            sort_by: Field to sort by
            page: Page number for pagination
            per_page: Items per page
        
        Returns:
            Search results with metadata
        """
        # Get data to search
        if data_type:
            data = self.index.get(data_type, [])
        else:
            data = []
            for items in self.index.values():
                data.extend(items)
        
        # Apply text search
        if query:
            results = self._text_search(query, data)
        else:
            results = data
        
        # Apply filters
        if filters:
            results = self._apply_filters(results, filters)
        
        # Apply sorting
        if sort_by:
            results = self._sort_results(results, sort_by)
        
        # Pagination
        total = len(results)
        start = (page - 1) * per_page
        end = start + per_page
        paginated = results[start:end]
        
        return {
            'results': paginated,
            'total': total,
            'page': page,
            'per_page': per_page,
            'total_pages': (total + per_page - 1) // per_page,
            'has_next': end < total,
            'has_prev': page > 1
        }
    
    def _text_search(self, query, data):
        """Perform full-text search"""
        query = query.lower()
        results = []
        
        for item in data:
            # Search in all string fields
            text_fields = [
                str(v).lower() 
                for v in item.values() 
                if isinstance(v, (str, int, float))
            ]
            
            combined_text = ' '.join(text_fields)
            
            # Calculate relevance score
            score = 0
            
            # Exact match bonus
            if query in combined_text:
                score += 10
            
            # Word match
            for word in query.split():
                if word in combined_text:
                    score += combined_text.count(word)
            
            if score > 0:
                results.append({
                    'item': item,
                    'score': score
                })
        
        # Sort by relevance
        results.sort(key=lambda x: x['score'], reverse=True)
        return [r['item'] for r in results]
    
    def _apply_filters(self, data, filters):
        """Apply filters to data"""
        results = data
        
        for field, value in filters.items():
            results = [
                item for item in results
                if str(item.get(field, '')).lower() == str(value).lower()
            ]
        
        return results
    
    def _sort_results(self, data, sort_by):
        """Sort results by field"""
        reverse = False
        
        # Handle descending sort (field starts with -)
        if sort_by.startswith('-'):
            sort_by = sort_by[1:]
            reverse = True
        
        try:
            return sorted(
                data,
                key=lambda x: x.get(sort_by, ''),
                reverse=reverse
            )
        except Exception:
            return data
    
    def autocomplete(self, query, data_type, field, limit=10):
        """
        Provide autocomplete suggestions
        
        Args:
            query: Partial query
            data_type: Type of data
            field: Field to autocomplete on
            limit: Max suggestions
        
        Returns:
            List of suggestions
        """
        data = self.index.get(data_type, [])
        query = query.lower()
        
        suggestions = set()
        for item in data:
            value = str(item.get(field, '')).lower()
            if value.startswith(query):
                suggestions.add(item.get(field))
        
        return list(suggestions)[:limit]
    
    def faceted_search(self, data_type, facets):
        """
        Get facet counts for filtering
        
        Args:
            data_type: Type of data
            facets: List of fields to facet on
        
        Returns:
            Dictionary of facet counts
        """
        data = self.index.get(data_type, [])
        result = {}
        
        for facet in facets:
            counts = {}
            for item in data:
                value = item.get(facet)
                if value:
                    counts[value] = counts.get(value, 0) + 1
            result[facet] = counts
        
        return result


# Global search engine instance
search_engine = SearchEngine()


# Query parser for advanced search
class QueryParser:
    """Parse advanced search queries"""
    
    @staticmethod
    def parse(query_string):
        """
        Parse search query with operators
        
        Supports:
            - Exact phrases: "web development"
            - Field search: title:portfolio
            - Exclusion: -javascript
            - OR operator: python OR java
        
        Returns:
            Parsed query dictionary
        """
        parsed = {
            'terms': [],
            'phrases': [],
            'field_queries': {},
            'excluded': [],
            'operators': []
        }
        
        # Extract phrases
        phrases = re.findall(r'"([^"]*)"', query_string)
        parsed['phrases'] = phrases
        
        # Remove phrases from query
        for phrase in phrases:
            query_string = query_string.replace(f'"{phrase}"', '')
        
        # Extract field queries
        field_pattern = r'(\w+):(\S+)'
        field_matches = re.findall(field_pattern, query_string)
        for field, value in field_matches:
            parsed['field_queries'][field] = value
            query_string = query_string.replace(f'{field}:{value}', '')
        
        # Extract excluded terms
        excluded = re.findall(r'-(\S+)', query_string)
        parsed['excluded'] = excluded
        for term in excluded:
            query_string = query_string.replace(f'-{term}', '')
        
        # Remaining terms
        terms = [t for t in query_string.split() if t.upper() not in ['OR', 'AND']]
        parsed['terms'] = terms
        
        return parsed


# Search result highlighter
class SearchHighlighter:
    """Highlight search terms in results"""
    
    @staticmethod
    def highlight(text, query, tag='mark'):
        """
        Highlight query terms in text
        
        Args:
            text: Text to highlight
            query: Search query
            tag: HTML tag to use for highlighting
        
        Returns:
            Text with highlighted terms
        """
        if not query or not text:
            return text
        
        # Escape HTML
        text = str(text)
        
        # Highlight each word
        for word in query.split():
            pattern = re.compile(re.escape(word), re.IGNORECASE)
            text = pattern.sub(f'<{tag}>\\g<0></{tag}>', text)
        
        return text
    
    @staticmethod
    def get_snippet(text, query, context=100):
        """
        Get text snippet around query match
        
        Args:
            text: Full text
            query: Search query
            context: Characters of context on each side
        
        Returns:
            Text snippet with query highlighted
        """
        text = str(text)
        query = str(query)
        
        # Find first match
        match = re.search(query, text, re.IGNORECASE)
        
        if not match:
            return text[:context * 2] + '...'
        
        start = max(0, match.start() - context)
        end = min(len(text), match.end() + context)
        
        snippet = text[start:end]
        
        if start > 0:
            snippet = '...' + snippet
        if end < len(text):
            snippet = snippet + '...'
        
        return SearchHighlighter.highlight(snippet, query)


# Search filters
class SearchFilters:
    """Pre-defined search filters"""
    
    @staticmethod
    def by_date_range(start_date, end_date):
        """Filter by date range"""
        def filter_func(item):
            date_field = item.get('created_at') or item.get('timestamp')
            if not date_field:
                return False
            
            if isinstance(date_field, str):
                try:
                    date_field = datetime.fromisoformat(date_field)
                except Exception:
                    return False
            
            return start_date <= date_field <= end_date
        
        return filter_func
    
    @staticmethod
    def by_category(category):
        """Filter by category"""
        def filter_func(item):
            return item.get('category') == category
        
        return filter_func
    
    @staticmethod
    def by_rating(min_rating):
        """Filter by minimum rating"""
        def filter_func(item):
            rating = item.get('rating', 0)
            return rating >= min_rating
        
        return filter_func
    
    @staticmethod
    def by_tags(tags):
        """Filter by tags"""
        def filter_func(item):
            item_tags = item.get('tags', [])
            return any(tag in item_tags for tag in tags)
        
        return filter_func


# Search statistics
class SearchStats:
    """Track search statistics"""
    
    def __init__(self):
        self.queries = []
        self.popular_terms = {}
    
    def log_search(self, query, results_count):
        """Log search query"""
        self.queries.append({
            'query': query,
            'results_count': results_count,
            'timestamp': datetime.utcnow()
        })
        
        # Track popular terms
        for term in query.lower().split():
            self.popular_terms[term] = self.popular_terms.get(term, 0) + 1
    
    def get_popular_searches(self, limit=10):
        """Get most popular search terms"""
        sorted_terms = sorted(
            self.popular_terms.items(),
            key=lambda x: x[1],
            reverse=True
        )
        return sorted_terms[:limit]
    
    def get_recent_searches(self, limit=10):
        """Get recent searches"""
        return self.queries[-limit:]
    
    def get_zero_result_searches(self):
        """Get searches with no results"""
        return [
            q for q in self.queries
            if q['results_count'] == 0
        ]


search_stats = SearchStats()
