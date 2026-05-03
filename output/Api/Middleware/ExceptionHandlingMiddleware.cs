using System.Text.Json;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using Core.Exceptions;

namespace Api.Middleware
{
    /// <summary>
    /// Middleware that handles exceptions globally and returns standardized error responses.
    /// </summary>
    public sealed class ExceptionHandlingMiddleware
    {
        private readonly RequestDelegate _next;

        /// <summary>
        /// Initializes a new instance of the <see cref="ExceptionHandlingMiddleware"/> class.
        /// </summary>
        /// <param name="next">The next middleware in the pipeline.</param>
        public ExceptionHandlingMiddleware(RequestDelegate next)
        {
            _next = next;
        }

        /// <summary>
        /// Invokes the middleware to handle exceptions.
        /// </summary>
        /// <param name="context">The HTTP context.</param>
        public async Task InvokeAsync(HttpContext context)
        {
            try
            {
                await _next(context);
            }
            catch (ProductNotFoundException ex)
            {
                await WriteErrorResponseAsync(context, StatusCodes.Status404NotFound, "Product Not Found", ex.Message);
            }
            catch (ProductOutOfStockException ex)
            {
                await WriteErrorResponseAsync(context, StatusCodes.Status404NotFound, "Out of Stock", ex.Message);
            }
            catch (InsufficientStockException ex)
            {
                await WriteErrorResponseAsync(context, StatusCodes.Status400BadRequest, "Insufficient Stock", ex.Message);
            }
            catch (ArgumentOutOfRangeException ex)
            {
                await WriteErrorResponseAsync(context, StatusCodes.Status400BadRequest, "Invalid Argument", ex.Message);
            }
            catch (System.Exception ex)
            {
                await WriteErrorResponseAsync(context, StatusCodes.Status500InternalServerError, "Internal Server Error", 
                    "An unexpected error occurred. Please try again later.");
            }
        }

        private static async Task WriteErrorResponseAsync(HttpContext context, int statusCode, string title, string detail)
        {
            context.Response.StatusCode = statusCode;
            context.Response.ContentType = "application/problem+json";

            var problemDetails = new ProblemDetails
            {
                Status = statusCode,
                Title = title,
                Detail = detail
            };

            var json = JsonSerializer.Serialize(problemDetails);
            await context.Response.WriteAsync(json);
        }
    }
}