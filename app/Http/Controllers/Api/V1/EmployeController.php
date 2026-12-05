<?php

namespace App\Http\Controllers\Api\V1;

use App\Http\Controllers\Controller;
use App\Http\Requests\StoreEmployeRequest;
use App\Http\Requests\UpdateEmployeRequest;
use App\Http\Resources\EmployeResource;
use App\Models\Employe;
use Illuminate\Support\Facades\Gate;

class EmployeController extends Controller
{
    public function index()
    {
        Gate::authorize('viewAny', Employe::class);
        return EmployeResource::collection(Employe::all());
    }

    public function store(StoreEmployeRequest $request)
    {
        Gate::authorize('create', Employe::class);
        $employe = Employe::create($request->validated());
        return new EmployeResource($employe);
    }

    public function show(Employe $employe)
    {
        Gate::authorize('view', $employe);
        return new EmployeResource($employe);
    }

    public function update(UpdateEmployeRequest $request, Employe $employe)
    {
        Gate::authorize('update', $employe);
        $employe->update($request->validated());
        return new EmployeResource($employe);
    }

    public function destroy(Employe $employe)
    {
        Gate::authorize('delete', $employe);
        $employe->delete();
        return response()->json(['message' => 'Employe deleted successfully'], 200);
    }
}