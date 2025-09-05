from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from products.models import Category, Product
from loyalty.models import Reward, UserProfile
from decimal import Decimal


class Command(BaseCommand):
    help = 'Carga datos de ejemplo en la base de datos'

    def handle(self, *args, **options):
        self.stdout.write('Cargando datos de ejemplo...')
        
        # Crear categorías
        categories_data = [
            {'name': 'Café', 'description': 'Bebidas de café calientes'},
            {'name': 'Bebidas Frías', 'description': 'Bebidas refrescantes'},
            {'name': 'Panadería', 'description': 'Productos de panadería frescos'},
            {'name': 'Comida', 'description': 'Comidas y snacks'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(f'Categoría creada: {category.name}')
        
        # Crear productos
        products_data = [
            {
                'name': 'Espresso',
                'description': 'Café espresso tradicional italiano',
                'price': Decimal('2500'),
                'image': 'https://images.unsplash.com/photo-1510707577719-ae7c14805e3a?w=300',
                'category': 'Café',
                'rating': Decimal('4.8'),
            },
            {
                'name': 'Cappuccino',
                'description': 'Espresso con leche vaporizada y espuma',
                'price': Decimal('3500'),
                'image': 'https://images.unsplash.com/photo-1572442388796-11668a67e53d?w=300',
                'category': 'Café',
                'rating': Decimal('4.9'),
            },
            {
                'name': 'Latte',
                'description': 'Espresso con leche vaporizada y arte latte',
                'price': Decimal('4000'),
                'image': 'https://images.unsplash.com/photo-1561882468-9110e03e0f78?w=300',
                'category': 'Café',
                'rating': Decimal('4.7'),
            },
            {
                'name': 'Americano',
                'description': 'Espresso diluido con agua caliente',
                'price': Decimal('3000'),
                'image': 'https://images.unsplash.com/photo-1497935586351-b67a49e012bf?w=300',
                'category': 'Café',
                'rating': Decimal('4.5'),
            },
            {
                'name': 'Frappé',
                'description': 'Café frío con hielo y crema batida',
                'price': Decimal('4500'),
                'image': 'https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=300',
                'category': 'Bebidas Frías',
                'rating': Decimal('4.6'),
            },
            {
                'name': 'Croissant',
                'description': 'Croissant francés recién horneado',
                'price': Decimal('2000'),
                'image': 'https://cloudfront-us-east-1.images.arcpublishing.com/infobae/OJP7C7C7LZHOJIGQZLL3TKE42A.jpg',
                'category': 'Panadería',
                'rating': Decimal('4.4'),
            },
            {
                'name': 'Muffin de Arándanos',
                'description': 'Muffin casero con arándanos frescos',
                'price': Decimal('2800'),
                'image': 'https://images.unsplash.com/photo-1607958996333-41aef7caefaa?w=300',
                'category': 'Panadería',
                'rating': Decimal('4.3'),
            },
            {
                'name': 'Sandwich Club',
                'description': 'Sandwich con pollo, tocino, lechuga y tomate',
                'price': Decimal('5500'),
                'image': 'https://media.elgourmet.com/recetas/cover_pv5iam8f1g_iStock-473336754.jpg',
                'category': 'Comida',
                'rating': Decimal('4.7'),
            },
        ]
        
        for prod_data in products_data:
            category = categories[prod_data['category']]
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'description': prod_data['description'],
                    'price': prod_data['price'],
                    'image': prod_data['image'],
                    'category': category,
                    'rating': prod_data['rating'],
                }
            )
            if created:
                self.stdout.write(f'Producto creado: {product.name}')
        
        # Crear recompensas
        rewards_data = [
            {
                'name': 'Café Gratis',
                'description': 'Un café espresso gratis',
                'points_cost': 100,
                'image': 'https://images.unsplash.com/photo-1510707577719-ae7c14805e3a?w=200'
            },
            {
                'name': '10% Descuento',
                'description': '10% de descuento en tu próxima compra',
                'points_cost': 150,
                'image': 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=200'
            },
            {
                'name': 'Combo Desayuno',
                'description': 'Café + croissant gratis',
                'points_cost': 200,
                'image': 'https://images.unsplash.com/photo-1495147466023-ac5c588e2e94?w=200'
            },
            {
                'name': '20% Descuento',
                'description': '20% de descuento en tu próxima compra',
                'points_cost': 300,
                'image': 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=200'
            }
        ]
        
        for reward_data in rewards_data:
            reward, created = Reward.objects.get_or_create(
                name=reward_data['name'],
                defaults=reward_data
            )
            if created:
                self.stdout.write(f'Recompensa creada: {reward.name}')
        
        # Crear usuario demo
        demo_user, created = User.objects.get_or_create(
            username='demo',
            defaults={
                'email': 'admin@cafe.com',
                'first_name': 'Usuario',
                'last_name': 'Demo',
            }
        )
        if created:
            demo_user.set_password('123456')
            demo_user.save()
            self.stdout.write('Usuario demo creado: demo/123456')
            
            # Crear perfil con puntos
            profile, created = UserProfile.objects.get_or_create(
                user=demo_user,
                defaults={'loyalty_points': 150}
            )
            if created:
                self.stdout.write('Perfil de usuario demo creado con 150 puntos')
        
        self.stdout.write(
            self.style.SUCCESS('Datos de ejemplo cargados exitosamente!')
        )

