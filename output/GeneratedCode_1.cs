// IProductRepository.cs
using System.Collections.Generic;
using System.Threading.Tasks;
using ECommerceCatalog.Models;

namespace ECommerceCatalog.Repositories
{
    /// <summary>
    /// Contract for product repository operations.
    /// </summary>
    public interface IProductRepository
    {
        /// <summary>
        /// Retrieves a product by its identifier asynchronously.
        /// </summary>
        Task<Product> GetProductByIdAsync(string id);

        /// <summary>
        /// Searches for products by category asynchronously.
        /// </summary>
        Task<List<Product>> SearchByCategoryAsync(string category);
    }
}