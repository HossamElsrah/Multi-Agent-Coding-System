// VIPCustomerDiscount.cs
namespace ECommerceCatalog.Services
{
    /// <summary>
    /// Discount strategy for VIP customers (20% off).
    /// </summary>
    public class VIPCustomerDiscount : ProductDiscountStrategy
    {
        public override decimal CalculateDiscount(Product product) => product.Price * 0.2m;
    }
}