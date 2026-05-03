using Microsoft.Extensions.DependencyInjection;
using Core.Discounts;
using Core.Interfaces;
using Core.Repositories;
using Core.Services;

namespace Infrastructure
{
    /// <summary>
    /// Extension methods for registering application services with the DI container.
    /// </summary>
    public static class DependencyInjectionModule
    {
        /// <summary>
        /// Registers all application services with the dependency injection container.
        /// </summary>
        /// <param name="services">The service collection to register services with.</param>
        public static void RegisterServices(this IServiceCollection services)
        {
            // Data Access Layer - Generic repository
            services.AddScoped(typeof(IRepository<>), typeof(GenericRepository<>));
            
            // Product repository
            services.AddScoped<IProductRepository, ProductRepository>();
            
            // Discount strategies and factory
            services.AddSingleton<DiscountStrategyFactory>();
            services.AddSingleton<IDiscountStrategyFactory>(sp => sp.GetRequiredService<DiscountStrategyFactory>());
            
            // Business Logic Layer
            services.AddScoped<ProductService>();
        }
    }
}