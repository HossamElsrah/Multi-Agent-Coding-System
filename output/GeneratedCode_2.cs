// IProductDiscount.cs
namespace ECommerceCatalog.Services
{
    /// <summary>
    /// Discount strategy interface.
    /// </summary>
    public interface IProductDiscount
    {
        /// <summary>
        /// Calculates the discount for a product.
        /// </summary>
        decimal CalculateDiscount(Product product);
    }
}