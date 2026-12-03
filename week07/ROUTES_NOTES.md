# Week 7: Routes Notes

### 1. Difference between path, route name and function

The path is the URL address a user enters in the browser. The route name is a name Django uses to identify the URL, while the function is the view that runs and returns the page.

For example:

`path("departments/", views.departments, name="departments")`

Here, `departments/` is the path, `views.departments` is the function, and `departments` is the route name.

### 2. What does reverse() do?

The `reverse()` function uses a route name to find and return its corresponding URL address. This means I can get a URL without having to type the address manually.

### 3. What happened in Part C, and why?

I changed the policies page address from `/policies/` to `/company-policies/` but kept the route name as `policies`.

When I used `reverse("hr:policies")`, it returned `/company-policies/`. The old `/policies/` address gave a 404 error, while `/company-policies/` opened successfully because it was the new registered path.

### 4. Deliberate mistake and how I fixed it

I deliberately misspelled the contact view function as `views.contcat` instead of `views.contact` in `hr/urls.py`.

The last line of the error was:

`AttributeError: module 'hr.views' has no attribute 'contcat'. Did you mean: 'contact'?`

This was a Python error (AttributeError), not a 404. I fixed it by correcting the spelling to `views.contact` and saving the file. I then ran `manage.py check`, which reported no issues.