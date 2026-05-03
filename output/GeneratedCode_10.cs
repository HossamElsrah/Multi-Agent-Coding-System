// IProductService.cs (extracted for clarity)
using System.Collections.Generic;
using System.Threading.Tasks;
using ECommerceCatalog.Models;

namespace ECommerceCatalog.Services
{
    /// <summary>
    /// Interface for product service operations.
    /// </summary>
    public interface IProductService
    {
        Task<(Product Product, decimal Discount)> GetProductWithDiscountAsync(string productId);
        Task<List<Product>> SearchByCategoryAsync(string category);
    }
}