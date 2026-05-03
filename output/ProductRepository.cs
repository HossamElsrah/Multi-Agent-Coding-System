// ProductRepository.cs
using System.Collections.Generic;
using System.Threading.Tasks;
using ECommerceCatalog.Models;

namespace ECommerceCatalog.Repositories
{
    /// <summary>
    /// Concrete implementation of the product repository.
    /// </summary>
    public class ProductRepository : IProductRepository
    {
        public async Task<Product> GetProductByIdAsync(string id)
        {
            await Task.Delay(100); // Simulated I/O
            return new Product
            {
                Id = id,
                Name = "Sample Product",
                Price = 100m,
                StockQuantity = 10,
                Category = "Electronics"
            };
        }

        public async Task<List<Product>> SearchByCategoryAsync(string category)
        {
            await Task.Delay(100);
            return new List<Product>
            {
                new Product { Id = "1", Name = "Product A", Price = 50m, StockQuantity = 5, Category = category },
                new Product { Id = "2", Name = "Product B", Price = 75m, StockQuantity = 3, Category = category }
            };
        }
    }
}