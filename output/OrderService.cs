// OrderService.cs
using System;
using System.Threading.Tasks;
using ECommerceCatalog.Models;

namespace ECommerceCatalog.Services
{
    /// <summary>
    /// Service for handling order‑related operations.
    /// </summary>
    public class OrderService : IOrderService
    {
        private readonly IProductService _productService;

        public OrderService(IProductService productService)
        {
            _productService = productService ?? throw new ArgumentNullException(nameof(productService));
        }

        public async Task<Order> PlaceOrderAsync(string productId)
        {
            if (string.IsNullOrWhiteSpace(productId))
                throw new ArgumentException("Product ID cannot be null or empty.", nameof(productId));

            var (product, discount) = await _productService.GetProductWithDiscountAsync(productId);

            return new Order
            {
                OrderId = Guid.NewGuid().ToString(),
                Product = product,
                Discount = discount,
                CreatedAt = DateTime.UtcNow
            };
        }
    }
}