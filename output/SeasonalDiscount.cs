// SeasonalDiscount.cs
namespace ECommerceCatalog.Services
{
    /// <summary>
    /// Discount strategy for seasonal promotions (50% off).
    /// </summary>
    public class SeasonalDiscount : ProductDiscountStrategy
    {
        public override decimal CalculateDiscount(Product product) => product.Price * 0.5m;
    }
}