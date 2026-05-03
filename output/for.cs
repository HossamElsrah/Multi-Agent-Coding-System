// ProductDiscountStrategy.cs
namespace ECommerceCatalog.Services
{
    /// <summary>
    /// Base class for discount strategies.
    /// </summary>
    public abstract class ProductDiscountStrategy : IProductDiscount
    {
        public abstract decimal CalculateDiscount(Product product);
    }
}