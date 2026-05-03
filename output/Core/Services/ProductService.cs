using System;
using Core.Discounts;
using Core.Entities;
using Core.Exceptions;
using Core.Interfaces;

namespace Core.Services
{
    /// <summary>
    /// Business logic for managing products and processing orders.
    /// </summary>
    public class ProductService
    {
        private readonly IProductRepository _repository;
        private readonly IDiscountStrategyFactory _discountFactory;

        /// <summary>
        /// Initializes a new instance of the <see cref="ProductService"/> class.
        /// </summary>
        /// <param name="repository">The product repository for data access.</param>
        /// <param name="discountFactory">The factory for obtaining appropriate discount strategies.</param>
        public ProductService(IProductRepository repository, IDiscountStrategyFactory discountFactory)
        {
            _repository = repository ?? throw new ArgumentNullException(nameof(repository));
            _discountFactory = discountFactory ?? throw new ArgumentNullException(nameof(discountFactory));
        }

        /// <summary>
        /// Places an order for a product with the specified quantity.
        /// </summary>
        /// <param name="productId">The product identifier to order.</param>
        /// <param name="quantity">The quantity to order.</param>
        /// <param name="customerType">The type of customer for discount determination.</param>
        /// <param name="isSeasonal">Whether seasonal discount should be applied.</param>
        /// <returns>The result of the order placement operation.</returns>
        /// <exception cref="ArgumentOutOfRangeException">Thrown when quantity is less than or equal to zero.</exception>
        /// <exception cref="ProductNotFoundException">Thrown when the product does not exist.</exception>
        /// <exception cref="ProductOutOfStockException">Thrown when the product has no stock.</exception>
        /// <exception cref="InsufficientStockException">Thrown when there is not enough stock for the requested quantity.</exception>
        public OrderResult PlaceOrder(int productId, int quantity, CustomerType customerType = CustomerType.Regular, bool isSeasonal = false)
        {
            if (quantity <= 0)
            {
                throw new ArgumentOutOfRangeException(nameof(quantity), "Quantity must be greater than zero.");
            }

            var product = _repository.GetById(productId);
            if (product == null)
            {
                throw new ProductNotFoundException(productId);
            }

            if (product.Stock <= 0)
            {
                throw new ProductOutOfStockException(productId);
            }

            if (product.Stock < quantity)
            {
                throw new InsufficientStockException(productId, quantity, product.Stock);
            }

            var success = _repository.DecreaseStock(productId, quantity);
            if (!success)
            {
                throw new InvalidOperationException("Failed to update inventory.");
            }

            _repository.IncrementPurchaseCount(productId, quantity);

            var discountStrategy = _discountFactory.GetStrategy(customerType, isSeasonal);
            var discountedPrice = discountStrategy.ApplyDiscount(product, product.Price * quantity);

            return new OrderResult
            {
                Success = true,
                FinalPrice = discountedPrice,
                DiscountType = discountStrategy.GetDiscountType()
            };
        }

        /// <summary>
        /// Gets the discounted price for a product using the specified discount strategy.
        /// </summary>
        /// <param name="product">The product to discount.</param>
        /// <param name="basePrice">The base price before discount.</param>
        /// <param name="customerType">The type of customer for discount determination.</param>
        /// <param name="isSeasonal">Whether seasonal discount should be applied.</param>
        /// <returns>The discounted price.</returns>
        public decimal GetDiscountedPrice(Product product, decimal basePrice, CustomerType customerType = CustomerType.Regular, bool isSeasonal = false)
        {
            var strategy = _discountFactory.GetStrategy(customerType, isSeasonal);
            return strategy.ApplyDiscount(product, basePrice);
        }
    }
}