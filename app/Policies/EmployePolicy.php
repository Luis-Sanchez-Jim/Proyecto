<?php

namespace App\Policies;

use App\Models\Employe;
use App\Models\User;
use Illuminate\Auth\Access\Response;

class EmployePolicy
{
    /**
     * Determine whether the user can view any models.
     */
    public function viewAny(User $user): bool { return true; }
    public function view(User $user, Employe $employe): bool { return true; }
    public function create(User $user): bool { return $user->role === 'admin'; }
    public function update(User $user, Employe $employe): bool { return $user->role === 'admin'; }
    public function delete(User $user, Employe $employe): bool { return $user->role === 'admin'; }

    /**
     * Determine whether the user can restore the model.
     */
    public function restore(User $user, Employe $employe): bool
    {
        return false;
    }

    /**
     * Determine whether the user can permanently delete the model.
     */
    public function forceDelete(User $user, Employe $employe): bool
    {
        return false;
    }
}
