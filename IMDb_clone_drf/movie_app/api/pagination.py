from rest_framework.pagination import PageNumberPagination

class MovieListPagination(PageNumberPagination):
    page_size=2
    page_size_query_param='size'
    page_query_param='p'
    max_page_size=4
    last_page_string='end'

class StreamListPagination(PageNumberPagination):
    page_size=2
    page_size_query_param='size'
    page_query_param='p'
    max_page_size=4
    last_page_string='end'
