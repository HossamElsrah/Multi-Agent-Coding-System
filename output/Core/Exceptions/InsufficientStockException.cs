using System;

namespace Core.Exceptions
{
    /// <summary>
    /// Exception thrown when there is insufficient stock to fulfill an order.
    /// </summary>
    public sealed class InsufficientStockException : Exception
    {
        /// <summary>
        /// Initializes a new instance of the <see cref="InsufficientStockException"/> class.
        /// </summary>
        /// <param name="productId">The product identifier.</param>
        /// <param name="requested">The requested quantity.</param>
        /// <param name="available">The available quantity.</param>
        public InsufficientStockException(int productId, int requested, int available)
            : base($"Insufficient stock for product {productId}. Requested: {requested}, Available: {available}")
        {
        }
    }
}