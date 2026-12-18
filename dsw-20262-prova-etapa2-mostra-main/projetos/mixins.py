'''class TicketFormSetMixin:
   def get_formset(self):
       kwargs = {"instance" : self.object}
       if self.request.method == "POST":
           kwargs["data"] = self.request.POST
           kwargs["files"] = self.request.FILES
       return FormSet(**kwargs)


   def get_context_data(self, **kwargs):
       context = super().get_context_data(**kwargs)
       context["formset"] = self.get_formset()
       return context


   def form_valid(self,form):
       formset = self.get_formset()
       if not formset.is_valid():
           return self.render_to_response(
               self.get_context_data(form = form, formset = formset)
           )
       with transaction.atomic():
           self.object = form.save()
           formset.instance = self.object
           formset.save()
       return redirect(self.get_success_url())'''

