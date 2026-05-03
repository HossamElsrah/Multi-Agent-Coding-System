using Core.Entities;
using Core.Exceptions;
using Core.Interfaces;

namespace Core.Repositories
{
    /// <summary>
    /// Specific repository for <see cref="Product"/> entities.
    /// </summary>
    public class ProductRepository : GenericRepository<Product>, IProductRepository
    {
        /// <inheritdoc />
        public void IncrementPurchaseCount(int productId, int quantity)
        {
            var product = GetById(productId);
            if (product != null)
            {
                product.PurchaseCount += quantity;
            }
        }

        /// <inheritdoc />
        public Product? GetAvailableProduct(int productId)
        {
            var product = GetById(productId);
            if (product?.Stock > 0)
            {
                return product;
            }
            return null;
        }

        /// <inheritdoc />
        public bool DecreaseStock(int productId, int quantity)
        {
            var product = GetById(productId);
            if (product == null || product.Stock < quantity)
            {
                return false;
            }

            product.Stock -= quantity;
            return true;
        }
    }
}