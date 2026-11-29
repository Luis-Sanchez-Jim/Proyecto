<?php

namespace App\Http\Controllers\Api\V1;

use App\Http\Controllers\Controller;
use App\Http\Requests\StoreProductoRequest;
use App\Http\Requests\UpdateProductoRequest;
use App\Http\Resources\ProductoResource;
use App\Models\Producto;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Gate;

class ProductoController extends Controller
{
    public function index()
    {
        Gate::authorize('viewAny', Producto::class);
        return ProductoResource::collection(Producto::with('proveedor')->get());
    }

    public function store(StoreProductoRequest $request)
    {
        Gate::authorize('create', Producto::class);
        $producto = Producto::create($request->validated());
        return new ProductoResource($producto);
    }

    public function show(Producto $producto)
    {
        Gate::authorize('view', $producto);
        return new ProductoResource($producto->load('proveedor'));
    }

    public function update(UpdateProductoRequest $request, Producto $producto)
    {
        Gate::authorize('update', $producto);
        $producto->update($request->validated());
        return new ProductoResource($producto);
    }

    public function destroy(Producto $producto)
    {
        Gate::authorize('delete', $producto);
        $producto->delete();
        return response()->json(['mensaje' => 'Producto eliminado'], 200);
    }

    public function buscarPorReferencia($referencia)
    {
        Gate::authorize('viewAny', Producto::class);
        $productos = Producto::with('proveedor')
            ->where('referencia', 'LIKE', "%{$referencia}%")
            ->get();

        return ProductoResource::collection($productos);
    }

    public function bajoInventario(Request $request)
    {
        Gate::authorize('viewAny', Producto::class);
        $limite = $request->query('limite', 5);
        $productos = Producto::with('proveedor')
            ->where('stock', '<=', $limite)
            ->get();

        return ProductoResource::collection($productos);
    }

    public function actualizarPrecioStock(Request $request, Producto $producto)
    {
        Gate::authorize('update', $producto);
        $datos = $request->validate([
            'precio' => 'sometimes|required|numeric|min:0',
            'stock'  => 'sometimes|required|integer|min:0',
        ]);

        $producto->update($datos);
        return new ProductoResource($producto);
    }
}
