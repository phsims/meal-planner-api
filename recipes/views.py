from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q

from .models import Tag, Ingredient, Recipe, RecipeIngredient
from .serializers import (
    TagSerializer,
    IngredientSerializer,
    RecipeListSerializer,
    RecipeDetailSerializer,
    RecipeCreateSerializer,
    RecipeIngredientSerializer,
    RecipeIngredientCreateSerializer,
)


class TagViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for viewing tags
    List and retrieve only (tags are managed in admin)
    """
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    lookup_field = 'slug'


class IngredientViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing ingredients
    CREATE: Authenticated users can add ingredients
    READ: Anyone can view ingredients
    UPDATE/DELETE: Only staff can modify
    """
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name', 'calories_per_100g', 'created_at']
    ordering = ['name']
    lookup_field = 'slug'


class RecipeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing recipes
    Supports CRUD operations with different serializers for list/detail
    """
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'cuisine']
    ordering_fields = ['created_at', 'total_calories', 'prep_time', 'cook_time']
    ordering = ['-created_at']
    lookup_field = 'slug'
    
    filterset_fields = {
        'status': ['exact'],
        'is_public': ['exact'],
        'cuisine': ['exact', 'icontains'],
        'total_calories': ['gte', 'lte'],
        'protein_g': ['gte', 'lte'],
        'carbs_g': ['gte', 'lte'],
        'fat_g': ['gte', 'lte'],
        'prep_time': ['gte', 'lte'],
        'tags__slug': ['exact'],
    }
    
    def get_queryset(self):
        """
        Filter recipes based on user permissions
        - Unauthenticated: Only approved + public
        - Authenticated: Own recipes + approved public
        - Staff: All recipes
        """
        queryset = Recipe.objects.select_related('created_by').prefetch_related('tags')
        
        if self.request.user.is_staff:
            return queryset
        
        if self.request.user.is_authenticated:
            return queryset.filter(
                Q(created_by=self.request.user) |
                Q(status='approved', is_public=True)
            )
        
        return queryset.filter(status='approved', is_public=True)
    
    def get_serializer_class(self):
        """Use different serializers for different actions"""
        if self.action == 'list':
            return RecipeListSerializer
        elif self.action == 'create':
            return RecipeCreateSerializer
        return RecipeDetailSerializer
    
    def perform_create(self, serializer):
        """Set the user who created the recipe"""
        serializer.save(created_by=self.request.user)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def add_ingredient(self, request, slug=None):
        """
        Add an ingredient to a recipe
        POST /api/recipes/{slug}/add_ingredient/
        Body: {ingredient: id, quantity: 100, unit: "g", notes: "chopped"}
        """
        recipe = self.get_object()
        
        # Check permissions
        if recipe.created_by != request.user and not request.user.is_staff:
            return Response(
                {'error': 'You can only modify your own recipes'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = RecipeIngredientCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(recipe=recipe)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def recalculate_nutrition(self, request, slug=None):
        """
        Recalculate nutrition from ingredients
        POST /api/recipes/{slug}/recalculate_nutrition/
        """
        recipe = self.get_object()
        
        if recipe.created_by != request.user and not request.user.is_staff:
            return Response(
                {'error': 'You can only modify your own recipes'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        recipe.calculate_nutrition()
        serializer = self.get_serializer(recipe)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def my_recipes(self, request):
        """
        Get current user's recipes
        GET /api/recipes/my_recipes/
        """
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentication required'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        recipes = self.get_queryset().filter(created_by=request.user)
        page = self.paginate_queryset(recipes)
        
        if page is not None:
            serializer = RecipeListSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = RecipeListSerializer(recipes, many=True)
        return Response(serializer.data)


class RecipeIngredientViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing recipe ingredients
    Typically accessed through recipe endpoints
    """
    queryset = RecipeIngredient.objects.select_related('recipe', 'ingredient')
    serializer_class = RecipeIngredientSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def perform_create(self, serializer):
        """Recalculate nutrition after adding ingredient"""
        recipe_ingredient = serializer.save()
        recipe_ingredient.recipe.calculate_nutrition()
    
    def perform_update(self, serializer):
        """Recalculate nutrition after updating ingredient"""
        recipe_ingredient = serializer.save()
        recipe_ingredient.recipe.calculate_nutrition()
    
    def perform_destroy(self, instance):
        """Recalculate nutrition after removing ingredient"""
        recipe = instance.recipe
        instance.delete()
        recipe.calculate_nutrition()

