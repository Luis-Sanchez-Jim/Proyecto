<?php

namespace App\Http\Controllers\Api\V1;

use App\Http\Controllers\Controller;
use App\Http\Requests\StoreProveedorRequest;
use App\Http\Requests\UpdateProveedorRequest;
use App\Http\Resources\ProveedorResource;
use App\Models\Proveedor;
use Illuminate\Support\Facades\Gate;

class ProveedorController extends Controller
{
    public function index()
    {
        Gate::authorize('viewAny', Proveedor::class);
        return ProveedorResource::collection(Proveedor::all());
    }

    public function store(StoreProveedorRequest $request)
    {
        Gate::authorize('create', Proveedor::class);
        $proveedor = Proveedor::create($request->validated());
        return new ProveedorResource($proveedor);
    }

    public function show(Proveedor $proveedor)
    {
        Gate::authorize('view', $proveedor);
        return new ProveedorResource($proveedor);
    }

    public function update(UpdateProveedorRequest $request, Proveedor $proveedor)
    {
        Gate::authorize('update', $proveedor);
        $proveedor->update($request->validated());
        return new ProveedorResource($proveedor);
    }

    public function destroy(Proveedor $proveedor)
    {
        Gate::authorize('delete', $proveedor);
        $proveedor->delete();
        return response()->json(['mensaje' => 'Proveedor eliminado'], 200);
    }

    public function productosPorProveedor(Proveedor $proveedor)
    {
        Gate::authorize('view', $proveedor);
        return new ProveedorResource($proveedor->load('productos'));
    }
}
