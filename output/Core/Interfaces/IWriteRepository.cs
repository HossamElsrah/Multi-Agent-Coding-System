namespace Core.Interfaces
{
    /// <summary>
    /// Repository contract for write operations (Commands).
    /// </summary>
    /// <typeparam name="T">Entity type that implements <see cref="IEntity"/>.</typeparam>
    public interface IWriteRepository<T> where T : class, IEntity
    {
        /// <summary>
        /// Adds a new entity to the repository.
        /// </summary>
        /// <param name="entity">The entity to add.</param>
        /// <returns>True if the entity was added successfully; otherwise false.</returns>
        bool Add(T entity);

        /// <summary>
        /// Removes an entity from the repository.
        /// </summary>
        /// <param name="entity">The entity to remove.</param>
        /// <returns>True if the entity was removed; otherwise false.</returns>
        bool Remove(T entity);

        /// <summary>
        /// Updates an existing entity in the repository.
        /// </summary>
        /// <param name="entity">The entity with updated values.</param>
        void Update(T entity);
    }
}