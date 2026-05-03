using System;

namespace Core.Exceptions
{
    /// <summary>
    /// Exception thrown when attempting to order a product that has no stock remaining.
    /// </summary>
    public sealed class ProductOutOfStockException : Exception
    {
        /// <summary>
        /// Initializes a new instance of the <see cref="ProductOutOfStockException"/> class.
        /// </summary>
        /// <param name="productId">The product identifier that is out of stock.</param>
        public ProductOutOfStockException(int productId)
            : base($"Product with ID {productId} is out of stock.")
        {
        }
    }
}