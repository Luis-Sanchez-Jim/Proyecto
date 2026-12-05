<?php

namespace App\Http\Controllers\Api\V1;

use Illuminate\Http\Request;
use App\Http\Controllers\Controller;
use App\Http\Requests\StoreReportRequest;
use App\Http\Requests\UpdateReportRequest;
use App\Http\Resources\ReportResource;
use App\Models\Report;
use Illuminate\Support\Facades\Gate;

class ReportController extends Controller
{
    public function index(Request $request)
    {
        Gate::authorize('viewAny', Report::class);

        $user = $request->user();

        $reports = $user->role === 'admin'
            ? Report::latest()->get()
            : Report::where('email', $user->email)->latest()->get();

        return ReportResource::collection($reports);
    }

    public function store(StoreReportRequest $request)
    {
        Gate::authorize('create', Report::class);
        $report = Report::create($request->validated());
        return new ReportResource($report);
    }

    public function show(Report $report)
    {
        Gate::authorize('view', $report);
        return new ReportResource($report);
    }

    public function update(UpdateReportRequest $request, Report $report)
    {
        Gate::authorize('update', $report);
        $report->update($request->validated());
        return new ReportResource($report);
    }

    public function destroy(Report $report)
    {
        Gate::authorize('delete', $report);
        $report->delete();
        return response()->json(['message' => 'Report deleted successfully'], 200);
    }
}
