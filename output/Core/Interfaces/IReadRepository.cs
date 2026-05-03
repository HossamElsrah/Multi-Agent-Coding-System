using System.Collections.Generic;
using Core.Entities;

namespace Core.Interfaces
{
    /// <summary>
    /// Repository contract for read-only operations (Queries).
    /// </summary>
    /// <typeparam name="T">Entity type that implements <see cref="IEntity"/>.</typeparam>
    public interface IReadRepository<T> where T : class, IEntity
    {
        /// <summary>
        /// Retrieves all entities from the repository.
        /// </summary>
        /// <returns>A list of all entities.</returns>
        List<T> GetAll();

        /// <summary>
        /// Retrieves an entity by its unique identifier.
        /// </summary>
        /// <param name="id">The entity identifier.</param>
        /// <returns>The entity if found; otherwise null.</returns>
        T? GetById(int id);
    }
}