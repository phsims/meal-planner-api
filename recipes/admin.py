from django.contrib import admin
from .models import Tag, Ingredient, Recipe, RecipeIngredient


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']


@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = [
        'name', 'calories_per_100g', 'protein_per_100g',
        'carbs_per_100g', 'fat_per_100g', 'is_allergen'
    ]
    list_filter = ['is_allergen', 'allergen_type']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}


class RecipeIngredientInline(admin.TabularInline):
    model = RecipeIngredient
    extra = 1
    fields = ['ingredient', 'quantity', 'unit', 'notes', 'order']


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = [
        'title', 'created_by', 'status', 'is_public',
        'total_calories', 'servings', 'created_at'
    ]
    list_filter = ['status', 'is_public', 'tags', 'cuisine', 'created_at']
    search_fields = ['title', 'description', 'instructions']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    inlines = [RecipeIngredientInline]
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'instructions', 'image')
        }),
        ('Metadata', {
            'fields': ('created_by', 'status', 'is_public', 'source_url')
        }),
        ('Nutrition', {
            'fields': (
                'total_calories', 'protein_g', 'carbs_g', 'fat_g', 'fiber_g', 'servings'
            ),
            'description': 'Nutrition is auto-calculated from ingredients'
        }),
        ('Details', {
            'fields': ('prep_time', 'cook_time', 'cuisine', 'tags')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        """Auto-set created_by if creating new recipe"""
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(RecipeIngredient)
class RecipeIngredientAdmin(admin.ModelAdmin):
    list_display = ['recipe', 'ingredient', 'quantity', 'unit', 'order']
    list_filter = ['unit']
    search_fields = ['recipe__title', 'ingredient__name']

