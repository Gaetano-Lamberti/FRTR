% Example 4.6 - integral method (DTBP, first vs second order)
t = [0 5 10 15 20 30 40 60]';
p = [8.00 9.59 11.03 12.32 13.49 15.48 17.09 19.46]'*1e3;
RT = 8.314*428;
CA = (3*p(1) - p)/(2*RT);                  % mol/m3
G  = [log(CA(1)./CA), 1./CA - 1/CA(1)];    % 1st, 2nd order
for j = 1:2
    k   = (t'*G(:,j))/(t'*t);              % line through 0
    res = G(:,j) - k*t;
    R2  = 1 - sum(res.^2)/sum((G(:,j) - mean(G(:,j))).^2);
    fprintf('order %d: k = %.4g, R2 = %.3f\n', j, k, R2)
    fprintf(' %.4f', res), disp(' ')
end
