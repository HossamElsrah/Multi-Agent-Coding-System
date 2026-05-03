using System;
using Core.Entities;

namespace Core.Discounts
{
    /// <summary>
    /// Factory that creates the appropriate discount strategy based on customer type and context.
    /// </summary>
    public sealed class DiscountStrategyFactory : IDiscountStrategyFactory
    {
        private readonly ZeroDiscount _zeroDiscount = new();
        private readonly SeasonalDiscount _seasonalDiscount = new();
        private readonly VIPCustomerDiscount _vipDiscount = new();

        /// <inheritdoc />
        public IDiscountStrategy GetStrategy(CustomerType customerType, bool isSeasonal = false)
        {
            return customerType switch
            {
                CustomerType.VIP when isSeasonal => _seasonalDiscount,
                CustomerType.VIP => _vipDiscount,
                _ when isSeasonal => _seasonalDiscount,
                _ => _zeroDiscount
            };
        }
    }
}