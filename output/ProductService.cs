// ProductService.cs
using System;
using System.Collections.Generic;
using System.Threading.Tasks;
using ECommerceCatalog.Exceptions;
using ECommerceCatalog.Models;
using ECommerceCatalog.Repositories;

namespace ECommerceCatalog.Services
{
    /// <summary>
    /// Service for handling product‑related operations.
    /// </summary>
    public class ProductService : IProductService
    {
        private readonly IProductRepository _productRepository;
        private readonly IProductDiscount _discountStrategy;

        public ProductService(IProductRepository productRepository, IProductDiscount discountStrategy)
        {
            _productRepository = productRepository ?? throw new ArgumentNullException(nameof(productRepository));
            _discountStrategy = discountStrategy ?? throw new ArgumentNullException(nameof(discountStrategy));
        }

        public async Task<(Product Product, decimal Discount)> GetProductWithDiscountAsync(string productId)
        {
            if (string.IsNullOrWhiteSpace(productId))
                throw new ArgumentException("Product ID cannot be null or empty.", nameof(productId));

            var product = await _productRepository.GetProductByIdAsync(productId);
            if (product == null)
                throw new ProductNotFoundException($"Product with ID '{productId}' not found.");

            if (!product.IsInStock())
                throw new ProductOutOfStockException($"{product.Name} is out of stock.");

            var discount = _discountStrategy.CalculateDiscount(product);
            return (product, discount);
        }

        public async Task<List<Product>> SearchByCategoryAsync(string category)
        {
            if (string.IsNullOrWhiteSpace(category))
                throw new ArgumentException("Category cannot be null or empty.", nameof(category));

            return await _productRepository.SearchByCategoryAsync(category);
        }
    }
}