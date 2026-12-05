<?php

namespace App\Http\Controllers\Api\V1;

use App\Http\Controllers\Controller;
use App\Http\Requests\StoreClientRequest;
use App\Http\Requests\UpdateClientRequest;
use App\Http\Resources\ClientResource;
use App\Models\Client;
use Illuminate\Support\Facades\Gate;

class ClientController extends Controller
{
    public function index()
    {
        Gate::authorize('viewAny', Client::class);
        return ClientResource::collection(Client::all());
    }

    public function store(StoreClientRequest $request)
    {
        Gate::authorize('create', Client::class);
        $client = Client::create($request->validated());
        return new ClientResource($client);
    }

    public function show(Client $client)
    {
        Gate::authorize('view', $client);
        return new ClientResource($client);
    }

    public function update(UpdateClientRequest $request, Client $client)
    {
        Gate::authorize('update', $client);
        $client->update($request->validated());
        return new ClientResource($client);
    }

    public function destroy(Client $client)
    {
        Gate::authorize('delete', $client);
        $client->delete();
        return response()->json(['message' => 'Client deleted successfully'], 200);
    }
}
