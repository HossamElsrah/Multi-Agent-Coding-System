// Order.cs
using System;

namespace ECommerceCatalog.Models
{
    /// <summary>
    /// Represents an order in the system.
    /// </summary>
    public class Order
    {
        public string OrderId { get; set; }
        public Product Product { get; set; }
        public decimal Discount { get; set; }
        public decimal FinalPrice => Product?.Price - Discount ?? 0;
        public DateTime CreatedAt { get; set; }
    }
}