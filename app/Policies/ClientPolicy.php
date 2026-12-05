<?php

namespace App\Policies;

use App\Models\Client;
use App\Models\User;
use Illuminate\Auth\Access\Response;

class ClientPolicy
{
    /**
     * Determine whether the user can view any models.
     */
    public function viewAny(User $user): bool { return $user->role === 'admin'; }
    public function view(User $user, Client $client): bool { return $user->role === 'admin'; }
    public function create(User $user): bool { return $user->role === 'admin'; }
    public function update(User $user, Client $client): bool { return $user->role === 'admin'; }
    public function delete(User $user, Client $client): bool { return $user->role === 'admin'; }
}
