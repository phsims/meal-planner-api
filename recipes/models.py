from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator

User = get_user_model()


class Tag(models.Model):
    """
    Dietary and category tags for recipes
    Examples: vegan, gluten-free, keto, high-protein, dairy-free
    """
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['slug']),
        ]
    
    def __str__(self):
        return self.name


class Ingredient(models.Model):
    """
    Ingredient database with nutrition information per 100g
    """
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True)
    
    # Nutrition per 100g
    calories_per_100g = models.DecimalField(
        max_digits=6, decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    protein_per_100g = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Protein in grams per 100g"
    )
    carbs_per_100g = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Carbohydrates in grams per 100g"
    )
    fat_per_100g = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Fat in grams per 100g"
    )
    fiber_per_100g = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(0)],
        default=0,
        help_text="Fiber in grams per 100g"
    )
    
    # Additional info
    is_allergen = models.BooleanField(default=False)
    allergen_type = models.CharField(
        max_length=50, blank=True,
        help_text="e.g., nuts, dairy, gluten, shellfish"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['slug']),
            models.Index(fields=['is_allergen']),
        ]
    
    def __str__(self):
        return self.name


class Recipe(models.Model):
    """
    Recipe model with nutrition information and relationships
    """
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    # Basic info
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField()
    instructions = models.TextField(help_text="Step-by-step cooking instructions")
    
    # Metadata
    created_by = models.ForeignKey(
        User, on_delete=models.CASCADE,
        related_name='recipes'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft'
    )
    is_public = models.BooleanField(default=True)
    
    # Nutrition (calculated from ingredients)
    total_calories = models.DecimalField(
        max_digits=7, decimal_places=2,
        validators=[MinValueValidator(0)],
        default=0
    )
    protein_g = models.DecimalField(
        max_digits=6, decimal_places=2,
        validators=[MinValueValidator(0)],
        default=0,
        help_text="Total protein in grams"
    )
    carbs_g = models.DecimalField(
        max_digits=6, decimal_places=2,
        validators=[MinValueValidator(0)],
        default=0,
        help_text="Total carbohydrates in grams"
    )
    fat_g = models.DecimalField(
        max_digits=6, decimal_places=2,
        validators=[MinValueValidator(0)],
        default=0,
        help_text="Total fat in grams"
    )
    fiber_g = models.DecimalField(
        max_digits=6, decimal_places=2,
        validators=[MinValueValidator(0)],
        default=0,
        help_text="Total fiber in grams"
    )
    
    # Additional details
    servings = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        help_text="Number of servings this recipe makes"
    )
    prep_time = models.PositiveIntegerField(
        null=True, blank=True,
        help_text="Preparation time in minutes"
    )
    cook_time = models.PositiveIntegerField(
        null=True, blank=True,
        help_text="Cooking time in minutes"
    )
    cuisine = models.CharField(max_length=100, blank=True)
    
    # Relationships
    ingredients = models.ManyToManyField(
        Ingredient,
        through='RecipeIngredient',
        related_name='recipes'
    )
    tags = models.ManyToManyField(
        Tag,
        related_name='recipes',
        blank=True
    )
    
    # Media
    image = models.ImageField(
        upload_to='recipes/%Y/%m/',
        null=True, blank=True
    )
    source_url = models.URLField(
        max_length=500, blank=True,
        help_text="Original source URL if imported"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['created_by', 'status']),
            models.Index(fields=['status', 'is_public']),
            models.Index(fields=['total_calories']),
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return self.title
    
    @property
    def total_time(self):
        """Total time in minutes (prep + cook)"""
        if self.prep_time and self.cook_time:
            return self.prep_time + self.cook_time
        return self.prep_time or self.cook_time
    
    @property
    def calories_per_serving(self):
        """Calories per serving"""
        if self.servings > 0:
            return self.total_calories / self.servings
        return 0
    
    def calculate_nutrition(self):
        """
        Calculate total nutrition from ingredients
        Should be called after adding/updating ingredients
        """
        recipe_ingredients = self.recipeingredient_set.all()
        
        total_calories = 0
        total_protein = 0
        total_carbs = 0
        total_fat = 0
        total_fiber = 0
        
        for ri in recipe_ingredients:
            # Calculate nutrition based on quantity (in grams)
            quantity_factor = ri.quantity_in_grams / 100
            
            total_calories += float(ri.ingredient.calories_per_100g) * quantity_factor
            total_protein += float(ri.ingredient.protein_per_100g) * quantity_factor
            total_carbs += float(ri.ingredient.carbs_per_100g) * quantity_factor
            total_fat += float(ri.ingredient.fat_per_100g) * quantity_factor
            total_fiber += float(ri.ingredient.fiber_per_100g) * quantity_factor
        
        self.total_calories = round(total_calories, 2)
        self.protein_g = round(total_protein, 2)
        self.carbs_g = round(total_carbs, 2)
        self.fat_g = round(total_fat, 2)
        self.fiber_g = round(total_fiber, 2)
        self.save()


class RecipeIngredient(models.Model):
    """
    Through model for Recipe-Ingredient relationship
    Stores quantity and unit for each ingredient in a recipe
    """
    UNIT_CHOICES = [
        ('g', 'Grams'),
        ('kg', 'Kilograms'),
        ('ml', 'Milliliters'),
        ('l', 'Liters'),
        ('tsp', 'Teaspoon'),
        ('tbsp', 'Tablespoon'),
        ('cup', 'Cup'),
        ('oz', 'Ounce'),
        ('lb', 'Pound'),
        ('piece', 'Piece'),
    ]
    
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE
    )
    ingredient = models.ForeignKey(
        Ingredient,
        on_delete=models.CASCADE
    )
    quantity = models.DecimalField(
        max_digits=8, decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    unit = models.CharField(
        max_length=10,
        choices=UNIT_CHOICES,
        default='g'
    )
    notes = models.CharField(
        max_length=200, blank=True,
        help_text="e.g., 'chopped', 'diced', 'optional'"
    )
    order = models.PositiveIntegerField(
        default=0,
        help_text="Order in which ingredient appears in recipe"
    )
    
    class Meta:
        ordering = ['order', 'id']
        unique_together = [['recipe', 'ingredient']]
    
    def __str__(self):
        return f"{self.quantity} {self.unit} {self.ingredient.name}"
    
    @property
    def quantity_in_grams(self):
        """
        Convert quantity to grams for nutrition calculation
        This is a simplified conversion - in production, use a proper conversion library
        """
        # Basic conversions (simplified)
        conversions = {
            'g': 1,
            'kg': 1000,
            'ml': 1,  # Approximate for liquids
            'l': 1000,
            'tsp': 5,
            'tbsp': 15,
            'cup': 240,
            'oz': 28.35,
            'lb': 453.59,
            'piece': 100,  # Average estimate
        }
        
        factor = conversions.get(self.unit, 1)
        return float(self.quantity) * factor

