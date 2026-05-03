using System;

namespace Core.Exceptions
{
    /// <summary>
    /// Exception thrown when a product cannot be found in the repository.
    /// </summary>
    public sealed class ProductNotFoundException : Exception
    {
        /// <summary>
        /// Initializes a new instance of the <see cref="ProductNotFoundException"/> class.
        /// </summary>
        /// <param name="productId">The product identifier that was not found.</param>
        public ProductNotFoundException(int productId)
            : base($"Product with ID {productId} was not found.")
        {
        }
    }
}