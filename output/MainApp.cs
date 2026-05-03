// MainApp.cs
using System;
using System.Threading.Tasks;
using Microsoft.Extensions.DependencyInjection;
using ECommerceCatalog.Models;
using ECommerceCatalog.Repositories;
using ECommerceCatalog.Services;
using ECommerceCatalog.Exceptions;

namespace ECommerceCatalog
{
    /// <summary>
    /// Demonstrates DI container usage and service orchestration.
    /// </summary>
    public class MainApp
    {
        public async Task Main()
        {
            // Configure DI
            var services = new ServiceCollection();
            services.AddScoped<IProductRepository, ProductRepository>();
            services.AddScoped<IProductDiscount, VIPCustomerDiscount>();
            services.AddScoped<IProductService, ProductService>();
            services.AddScoped<IOrderService, OrderService>();

            var provider = services.BuildServiceProvider();

            var orderService = provider.GetRequiredService<IOrderService>();

            try
            {
                var order = await orderService.PlaceOrderAsync("1");

                Console.WriteLine("Order placed successfully!");
                Console.WriteLine($"Order ID: {order.OrderId}");
                Console.WriteLine($"Product: {order.Product.Name}");
                Console.WriteLine($"Original Price: {order.Product.Price:C}");
                Console.WriteLine($"Discount: {order.Discount:C}");
                Console.WriteLine($"Final Price: {order.FinalPrice:C}");
            }
            catch (ProductNotFoundException ex)
            {
                Console.WriteLine($"Product not found: {ex.Message}");
            }
            catch (ProductOutOfStockException ex)
            {
                Console.WriteLine($"Out of stock: {ex.Message}");
            }
            catch (Exception ex)
            {
                Console.WriteLine($"Unexpected error: {ex.Message}");
            }
        }
    }
}