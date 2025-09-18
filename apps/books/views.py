from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer
import requests

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by('-created_at')
    serializer_class = BookSerializer
    permission_classes = [permissions.AllowAny]

    @action(detail=False, methods=['post'])
    def import_google(self, request):
        query = request.data.get('q')
        if not query:
            return Response({'error': 'Informe um parâmetro q'}, status=400)
        url = f"https://www.googleapis.com/books/v1/volumes?q={query}"
        r = requests.get(url)
        if r.status_code != 200:
            return Response({'error': 'Erro ao buscar Google Books'}, status=500)

        data = r.json().get('items', [])
        books = []
        for item in data:
            volume = item.get('volumeInfo', {})
            gbid = item.get('id')
            sale_info = item.get("saleInfo", {})
            retail_price = sale_info.get("retailPrice", {}).get("amount", 0.0)
            
            book, _ = Book.objects.get_or_create(
                google_books_id=gbid,
                defaults={
                    'title': volume.get('title', 'Sem título'),
                    'authors': ', '.join(volume.get('authors', [])),
                    'category': ', '.join(volume.get('categories', [])) if volume.get('categories') else '',
                    'published_date': volume.get('publishedDate', ''),
                    'cover_url': volume.get('imageLinks', {}).get('thumbnail',''),
                    'synopsis': volume.get('description',''),
                    'pages': volume.get('pageCount',0),
                    'publisher': volume.get('publisher',''),
                    'price': retail_price  # 👈 agora tenta pegar da API
                }
            )
            books.append(book)

        serializer = self.get_serializer(books, many=True)
        return Response(serializer.data)