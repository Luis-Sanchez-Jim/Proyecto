<?php

namespace App\Policies;

use App\Models\Report;
use App\Models\User;
use Illuminate\Auth\Access\Response;

class ReportPolicy
{
    /**
     * Determine whether the user can view any models.
     */
    public function viewAny(User $user): bool
    {
        return in_array($user->role, ['admin', 'user']);
    }

    public function view(User $user, Report $report): bool
    {
        // Admin ve cualquier reporte; user solo los que tengan su mismo email
        return $user->role === 'admin' || $report->email === $user->email;
    }

    public function create(User $user): bool
    {
        return in_array($user->role, ['admin', 'user']);
    }

    public function update(User $user, Report $report): bool
    {
        return $user->role === 'admin';
    }

    public function delete(User $user, Report $report): bool
    {
        return $user->role === 'admin';
    }

}
