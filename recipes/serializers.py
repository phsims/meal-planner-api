from rest_framework import serializers
from .models import Tag, Ingredient, Recipe, RecipeIngredient


class TagSerializer(serializers.ModelSerializer):
    """Serializer for dietary and category tags"""
    
    class Meta:
        model = Tag
        fields = ['id', 'name', 'slug', 'description', 'created_at']
        read_only_fields = ['created_at']


class IngredientSerializer(serializers.ModelSerializer):
    """Serializer for ingredients"""
    
    class Meta:
        model = Ingredient
        fields = [
            'id', 'name', 'slug',
            'calories_per_100g', 'protein_per_100g', 'carbs_per_100g',
            'fat_per_100g', 'fiber_per_100g',
            'is_allergen', 'allergen_type',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class RecipeIngredientSerializer(serializers.ModelSerializer):
    """Serializer for recipe ingredients with detailed ingredient info"""
    ingredient_name = serializers.CharField(source='ingredient.name', read_only=True)
    ingredient_details = IngredientSerializer(source='ingredient', read_only=True)
    
    class Meta:
        model = RecipeIngredient
        fields = [
            'id', 'ingredient', 'ingredient_name', 'ingredient_details',
            'quantity', 'unit', 'notes', 'order'
        ]


class RecipeListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for recipe lists"""
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    calories_per_serving = serializers.DecimalField(
        max_digits=7, decimal_places=2, read_only=True
    )
    total_time = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Recipe
        fields = [
            'id', 'title', 'slug', 'description',
            'created_by', 'created_by_username',
            'status', 'is_public',
            'total_calories', 'calories_per_serving',
            'protein_g', 'carbs_g', 'fat_g',
            'servings', 'prep_time', 'cook_time', 'total_time',
            'cuisine', 'tags', 'image',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_by', 'created_at', 'updated_at']


class RecipeDetailSerializer(serializers.ModelSerializer):
    """Detailed serializer for single recipe with all relationships"""
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    tag_ids = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Tag.objects.all(),
        source='tags', write_only=True
    )
    recipe_ingredients = RecipeIngredientSerializer(
        source='recipeingredient_set', many=True, read_only=True
    )
    calories_per_serving = serializers.DecimalField(
        max_digits=7, decimal_places=2, read_only=True
    )
    total_time = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Recipe
        fields = [
            'id', 'title', 'slug', 'description', 'instructions',
            'created_by', 'created_by_username',
            'status', 'is_public',
            'total_calories', 'calories_per_serving',
            'protein_g', 'carbs_g', 'fat_g', 'fiber_g',
            'servings', 'prep_time', 'cook_time', 'total_time',
            'cuisine', 'tags', 'tag_ids',
            'recipe_ingredients',
            'image', 'source_url',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_by', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        """Handle tags when creating recipe"""
        tags = validated_data.pop('tags', [])
        recipe = Recipe.objects.create(**validated_data)
        recipe.tags.set(tags)
        return recipe
    
    def update(self, instance, validated_data):
        """Handle tags when updating recipe"""
        tags = validated_data.pop('tags', None)
        
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        if tags is not None:
            instance.tags.set(tags)
        
        return instance


class RecipeIngredientCreateSerializer(serializers.ModelSerializer):
    """Serializer for adding ingredients to a recipe"""
    
    class Meta:
        model = RecipeIngredient
        fields = ['ingredient', 'quantity', 'unit', 'notes', 'order']
    
    def create(self, validated_data):
        """Create recipe ingredient and recalculate nutrition"""
        recipe_ingredient = RecipeIngredient.objects.create(**validated_data)
        # Recalculate recipe nutrition
        recipe_ingredient.recipe.calculate_nutrition()
        return recipe_ingredient


class RecipeCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating recipes with ingredients"""
    ingredients_list = RecipeIngredientCreateSerializer(many=True, write_only=True, required=False)
    tag_ids = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Tag.objects.all(),
        source='tags', write_only=True, required=False
    )
    
    class Meta:
        model = Recipe
        fields = [
            'title', 'slug', 'description', 'instructions',
            'servings', 'prep_time', 'cook_time', 'cuisine',
            'tag_ids', 'ingredients_list', 'image', 'source_url', 'is_public'
        ]
    
    def create(self, validated_data):
        """Create recipe with ingredients and calculate nutrition"""
        ingredients_list = validated_data.pop('ingredients_list', [])
        tags = validated_data.pop('tags', [])
        
        # Set the user who created the recipe
        validated_data['created_by'] = self.context['request'].user
        
        recipe = Recipe.objects.create(**validated_data)
        recipe.tags.set(tags)
        
        # Add ingredients
        for ingredient_data in ingredients_list:
            RecipeIngredient.objects.create(recipe=recipe, **ingredient_data)
        
        # Calculate nutrition
        recipe.calculate_nutrition()
        
        return recipe
