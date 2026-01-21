from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_cookie, vary_on_headers

from django.db.models import Max
from django.http import JsonResponse
from api.serializers import ProductSerializer,OrderSerializer, ProductInfoSerializer, ProductReviewSerializer, ReviewReplySerializer
from api.models import Product,Order, Review, ReviewReply
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.authentication import BasicAuthentication, SessionAuthentication
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination

class CsrfExemptSessionAuthentication(SessionAuthentication):
    def enforce_csrf(self, request):
        return  # To not perform the csrf check previously happening

#Class based view for listing products
class ProductListAPIView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
class ProductCreateAPIView(generics.CreateAPIView):
    model = Product
    serializer_class = ProductSerializer 
    
    def get_permissions(self):
        self.permission_classes = [AllowAny]
        if self.request.method == 'POST':
            self.permission_classes = [IsAdminUser]
        return super().get_permissions()
    
class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.order_by('pk')
    serializer_class = ProductSerializer 
    filterset_fields = ('name', 'price')  
    # pagination_class = PageNumberPagination    
    # pagination_class.page_size = 2
    # pagination_class.page_query_param = 'page_size'
    # pagination_class.max_page_size = 5
    # pagination_class.page_size_query_param = 'size'
    pagination_class = LimitOffsetPagination
    
    
    
# Function based view for product detail
# @api_view(['GET'])
# def product_list(request):
#     products = Product.objects.all()
#     serializer = ProductSerializer(products,many=True)
#     return Response(
#         serializer.data,
#     )

#class based view for product detail
# class ProductDetailAPIView(generics.RetrieveAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
    
class ProductDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    def get_permissions(self):
        self.permission_classes = [AllowAny]
        if self.request.method == ['PUT', 'PATCH', 'DELETE']:
            self.permission_classes = [IsAdminUser]
        return super().get_permissions()    
    
#Function based view for product detail    
# @api_view(['GET'])    
# def product_detail(request, pk):
#     products = get_object_or_404(Product, pk=pk)
#     serializer = ProductSerializer(products)
#     return Response(
#         serializer.data,
#     )   

# class OrderListAPIView(generics.ListAPIView):
#     queryset = Order.objects.prefetch_related('items','items__product').all()
#     serializer_class = OrderSerializer
    
# class UserOrderListAPIView(generics.ListAPIView):
#     queryset = Order.objects.prefetch_related('items','items__product').all()
#     serializer_class = OrderSerializer
#     permission_classes = [
#         IsAuthenticated,
#         IsAdminUser,
#         AllowAny,
#         ]
    
# def get_queryset(self):
#         user = self.request.user
#         qs = super().get_queryset()
#         return qs.filter(user=user)    
  
#Function based view for order list    
# @api_view(['GET'])
# def order_list(request):
#     orders = Order.objects.prefetch_related('items','items__product').all()
#     serializer = OrderSerializer(orders,many=True)
#     return Response(
#         serializer.data,
#     )  

class ProductInfoAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductInfoSerializer({
            'product': products,
            'count': len(products),
            'max_price': products.aggregate(max_price = Max('price'))['max_price']
        })
        return Response(serializer.data)

#Function based view for product info    
# @api_view(['GET'])
# def product_info(request):
#     products = Product.objects.all()
#     serializer = ProductInfoSerializer({
#         'product': products,
#         'count': len(products),
#         'max_price': products.aggregate(max_price = Max('price'))['max_price']
#     })
#     return Response(
#         serializer.data,
#     )          

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.prefetch_related('items','items__product').all()
    serializer_class = OrderSerializer
    permission_classes = [AllowAny]
    
    
class ReviewListCreateView(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ProductReviewSerializer
    authentication_classes = [CsrfExemptSessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user) 
        
class ReviewReplyListCreateView(generics.ListCreateAPIView):
    queryset = ReviewReply.objects.all() 
    serializer_class = ReviewReplySerializer
    authentication_classes = [CsrfExemptSessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)        