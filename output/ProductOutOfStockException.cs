// ProductOutOfStockException.cs
using System;

namespace ECommerceCatalog.Exceptions
{
    /// <summary>
    /// Exception thrown when a product is out of stock.
    /// </summary>
    public class ProductOutOfStockException : Exception
    {
        public ProductOutOfStockException(string message) : base(message) { }
    }
}