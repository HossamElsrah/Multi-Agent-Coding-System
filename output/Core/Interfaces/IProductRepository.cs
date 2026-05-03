using Core.Entities;

namespace Core.Interfaces
{
    /// <summary>
    /// Repository contract specialized for <see cref="Product"/> entities.
    /// </summary>
    public interface IProductRepository : IRepository<Product>
    {
        /// <summary>
        /// Increments the purchase count for a product by the specified quantity.
        /// </summary>
        /// <param name="productId">The product identifier.</param>
        /// <param name="quantity">The quantity to add to the purchase count.</param>
        void IncrementPurchaseCount(int productId, int quantity);

        /// <summary>
        /// Retrieves a product by its identifier if it exists and has stock available.
        /// </summary>
        /// <param name="productId">The product identifier.</param>
        /// <returns>The product if found and in stock; otherwise null.</returns>
        Product? GetAvailableProduct(int productId);

        /// <summary>
        /// Decreases the stock of a product by the specified quantity.
        /// </summary>
        /// <param name="productId">The product identifier.</param>
        /// <param name="quantity">The quantity to decrease.</param>
        /// <returns>True if stock was decreased; otherwise false.</returns>
        bool DecreaseStock(int productId, int quantity);
    }
}